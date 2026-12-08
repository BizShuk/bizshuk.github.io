# Wallet & Payment Gateway 深度架構實戰指南

本指南為 [README.md](README.md) 的完整技術展開, 聚焦 **電子錢包複式帳務 (Wallet & Double-Entry Ledger)、支付閘道編排 (Payment Gateway & Multi-PSP Orchestration)、T+0/T+1 三方對帳、PCI-DSS 邊界隔離**, 並提供 **Java vs. Go** 實戰程式碼對照、10 題跨職級面試與評分準則, 以及對位 [Resume.md](../../resume/Resume.md) 的 6 題 Grill-Me 深挖題庫.

> 配合閱讀: [路線圖總覽與 JD 矩陣 (README.md)](README.md) · [互動式網頁版 (index.html)](index.html)

---

## 目錄

1. [Wallet Architecture: 核心錢包、複式帳本與熱點治理](#1-wallet-architecture-核心錢包複式帳本與熱點治理)
2. [Payment Gateway Architecture: PSP 編排、冪等、Webhook 與 PCI 隔離](#2-payment-gateway-architecture-psp-編排冪等webhook-與-pci-隔離)
3. [Business Domain Deep Dive: Billing Account, C&S, Refund & Chargeback](#3-business-domain-deep-dive-billing-account-cs-refund--chargeback)
4. [Java vs. Go 金流核心程式碼實作對照](#4-java-vs-go-金流核心程式碼實作對照)
5. [跨職級系統設計與組織決策題庫 (Q1 – Q14, 含評分準則)](#5-跨職級系統設計與組織決策題庫-q1--q14-含評分準則)
6. [Resume 錨點「Grill-Me」自我深挖題庫 (G1 – G6)](#6-resume-錨點grill-me自我深挖題庫-g1--g6)

---

## 1. Wallet Architecture: 核心錢包、複式帳本與熱點治理

電子錢包是所有金融科技與商業交易平台中容錯率最低的核心域: 一旦出現浮點精度漂移、熱點帳戶鎖死、重複扣款或未知超時誤解凍, 便直接造成真金白銀資損.

### 1.1 Double-Entry Ledger Schema (`accounts`, `journal_entries`, `postings`)

1. **最小整數貨幣單位 (`int64` / `BIGINT`)**:
   - 全系統所有金額一律以 `BIGINT` (`int64`) 儲存最小貨幣單位 (例如 USD cents = `1999` 代表 `$19.99`, JPY = `1000` 代表 `¥1,000`), 嚴禁任何 `FLOAT` / `DOUBLE` 參與運算.
2. **不可變複式分錄 (Append-Only Double-Entry)**:
   - 每一筆業務異動建立一筆 `journal_entries` 憑證, 下轄兩筆以上 `postings` 明細, 交易提交前強制滿足 **`SUM(direction * amount) == 0`** (即借貸總額相等).
   - 任何退款、撤銷或對帳調帳一律寫入**反向紅沖分錄**, 絕不 `UPDATE` 或 `DELETE` 歷史分錄.

```sql
CREATE TABLE accounts (
    account_id     BIGINT PRIMARY KEY,
    owner_id       VARCHAR(64) NOT NULL,
    account_type   ENUM('USER_AVAILABLE', 'USER_FROZEN', 'MERCHANT_SETTLE', 'PLATFORM_FEE', 'CLEARING') NOT NULL,
    currency       CHAR(3) NOT NULL,
    balance_minor  BIGINT NOT NULL DEFAULT 0, -- 最小貨幣單位 (如 cents)
    version        BIGINT NOT NULL DEFAULT 0,
    UNIQUE KEY uk_owner_type_ccy (owner_id, account_type, currency)
);

CREATE TABLE journal_entries (
    journal_id      BIGINT PRIMARY KEY,
    idempotency_key VARCHAR(128) NOT NULL,
    biz_type        VARCHAR(32) NOT NULL, -- FREEZE, CAPTURE, RELEASE, REFUND, CHARGEBACK
    biz_ref_id      VARCHAR(64) NOT NULL,
    created_at      DATETIME(6) NOT NULL,
    UNIQUE KEY uk_idem (idempotency_key)
);

CREATE TABLE postings (
    posting_id  BIGINT PRIMARY KEY,
    journal_id  BIGINT NOT NULL,
    account_id  BIGINT NOT NULL,
    direction   TINYINT NOT NULL, -- +1 = Debit/In, -1 = Credit/Out
    amount      BIGINT NOT NULL CHECK (amount > 0),
    created_at  DATETIME(6) NOT NULL,
    KEY idx_account_time (account_id, created_at)
);
```

### 1.2 熱點帳戶鎖競爭解法 (Balance Sub-bucketing & Batch Ledgering)

平台手續費戶、行銷補貼戶或大型頭部商家在促銷期間每秒數萬筆入帳, 若全部競爭同一行 `accounts.balance_minor` 行鎖, DB 連線池與行鎖等待會立即雪崩.

1. **Balance Sub-bucketing (餘額分桶)**:
   - 將單一熱點帳戶預先拆分為 `N` 個子帳戶 (`bucket_0 .. bucket_{N-1}`), 寫入時依 `hash(order_id) % N` 路由把單行鎖競爭分散 `N` 倍.
   - 讀取可用餘額時彙總 `N` 個子桶, 並定期由背景任務將零散子桶餘額歸集回主帳戶.
2. **Batch Ledgering (非同步批次合併入帳)**:
   - 高頻寫入先落不可變流水 (`postings` Append-Only Insert 或分區 MQ), 不在同步路徑 `UPDATE` 熱點帳戶總餘額; 由單一分區聚合 Worker 每 `100-500 ms` 將同帳戶多筆變動合併為單筆彙總 Update 寫回 `accounts.balance_minor`, 用毫秒級可見性延遲換取吞吐量數量級提升.
3. **分片路由取捨 (對位 ByteDance Wallet 實戰)**:
   - 一般用戶帳務採 `user_id` 為主分片鍵確保單用戶交易本地 ACID; 遇大型營銷/清算熱點場景則改按 `order_id` 分片寫流水再彙總, 避免單一 Shard 被打爆.

### 1.3 Freeze / Capture / Release 狀態機與 Read Timeout 未知態

- **預授權資金流**: `INIT -> FROZEN (Available 轉 Frozen) -> CAPTURING -> CAPTURED (Frozen 轉 Clearing/Merchant)` 或 `RELEASING -> RELEASED` (取消解凍).
- **Read Timeout 鐵律 (Unknown State)**:
  - 呼叫帳務或下游金流服務收到 Read Timeout / Network Reset 時屬於 **Unknown State**, **嚴禁直接判失敗執行 Release 解凍** (否則下游實際已扣款但你又解凍額度, 必生雙倍資金資損).
  - 正確做法: 單據停留在中間態 (`CAPTURING` / `RELEASING`), 由補償 Worker 攜帶**同一組冪等鍵**採「**非同步回調為主 + 有限次數指數退避主動查詢為輔**」收斂; 超出最大重試視窗轉入對帳人工處置佇列.
- **多帳戶鎖定順序**: 同交易涉及雙方帳戶扣款與入帳時, 一律依 `ORDER BY account_id ASC` 固定升序加鎖, 從根本消除死鎖循環等待.

### 1.4 T+0 流式 + T+1 批次三方自動化對帳

1. **T+0 流式對帳 (分鐘級準即時)**:
   - 比對三份資料源是否一致: 「業務訂單狀態聚合金額」 vs. 「錢包凍結與可用餘額變動」 vs. 「複式記帳 `postings` 明細」.
2. **T+1 批次對帳 (日切全量)**:
   - 每日拉取外部 PSP / 銀行清算對帳檔, 與內部 `journal_entries` 逐筆核對金額、幣別、手續費與狀態 (抓出長款、短款與狀態漂移).
3. **止損優先鐵律**:
   - 發現 Diff 一律**先自動掛起異常訂單與對應帳戶出金權限**並發 P0 告警; 僅對明確超時且狀態完全可驗證的中間態自動補償, 絕不盲目自動補發資金.

### 1.5 多區域高可用拓撲 (Multi-Region HA)

- 避開跨洲分散式鎖 (`100-200 ms` RTT 會直接打垮高併發寫入).
- 按業務區域或 `currency` 切分 **Home Region** 分片雙活: 同城多可用區同步複製保 `RPO = 0`, 跨洲際走非同步複製與最終合規一致性 (對位 Data SDLC).

---

## 2. Payment Gateway Architecture: PSP 編排、冪等、Webhook 與 PCI 隔離

### 2.1 PSP Orchestration & Smart Routing

- 透過統一 **Anti-Corruption Layer (ACL)** 抽象閘道整合多個上游 PSP (如 Stripe, Adyen, 區域本地收單行 / LPM).
- **動態路由引擎**: 綜合評估「通道手續費 (MDR / Interchange)」、「即時授權成功率 (Auth Rate, 滑動視窗計算)」、「幣別與發卡行國家親和性」及「各 PSP 獨立 **Circuit Breaker** 健康狀態」動態計算權重.
- **故障秒級切換**: 當單一 PSP 5xx 飆升或 P99 延遲超標觸發熔斷, 流量在毫秒級無感切換至備援 PSP.

### 2.2 End-to-End Idempotency Key (`idempotency_key` + `request_hash`)

所有支付意圖建立、請款與退款 API 強制要求 Client 帶 `Idempotency-Key` (UUID), 後端鎖定 `(merchant_id, idempotency_key)` 唯一索引並儲存 `SHA-256(canonical_request_payload)`:

| 情境 | Key 存在 | `request_hash` 相符 | 處理狀態 | HTTP 回應與行為 |
| --- | --- | --- | --- | --- |
| 首次請求 | 否 | - | 建立中 | 寫入佔位紀錄, 執行扣款並持久化結果 |
| 網路重試 | 是 | 是 | 已完成 | 直接重播首次快取的回應結果 (`200` / `201`) |
| 併發連點 | 是 | 是 | 處理中 | 回 `409 Conflict` (提示稍後查詢/重試) |
| 惡意/錯用改包 | 是 | **否** (如金額/幣別被改) | 任意 | 嚴格攔截並回 `422 Unprocessable Entity` |

### 2.3 Auth / Capture / Void / Refund / Chargeback 生命週期

- **Auth vs. Capture**: Auth 僅做額度圈存 (授權保留), Capture 才真正觸發資金請款 (支援多次部分請款, 累加不可超過 Auth 上限).
- **Void vs. Refund**: 清算截帳前取消交易走 **Void** (解除圈存, 通常免通道退貨費); 已清算請款後退回走 **Refund** (支援部分退款累加校驗).
- **Chargeback / Dispute**: 獨立追蹤拒付爭議狀態機 (`DISPUTE_OPEN -> EVIDENCE_SUBMITTED -> WON / LOST`), 觸發時即時與風控/對帳聯動凍結相關商戶待結算餘額.

### 2.4 Webhook 安全驗簽、亂序與 DLQ

1. **驗簽與防重放**:
   - 必須使用**未經 JSON 重新序列化的 Raw Body** 計算 `HMAC-SHA256`.
   - 使用 **Constant-Time Compare** (`hmac.Equal` / `MessageDigest.isEqual`) 防止時序側信道攻擊.
   - 驗證 Signature Header 內的 Timestamp 落在容許時間窗 (如 `<= 5 分鐘`) 內, 擋掉歷史封包重放.
2. **亂序與投遞容錯**:
   - 網路重試常導致 `payment.succeeded` 比 `payment.created` 先到, 或同一通知連送 5 次.
   - 處理器先寫入 `webhook_events(provider, event_id)` 唯一索引去重, 再對核心交易表執行 **狀態機 CAS** (明確禁止終態 `REFUNDED` / `CAPTURED` 被遲到舊事件覆蓋逆轉).
   - 暫時性失敗採 Exponential Backoff + Jitter 重試; 超過上限進入 Dead Letter Queue (DLQ) 並提供人工檢視與安全 Replay 工具.

### 2.5 PCI-DSS Scope Minimization (Tokenization Vault)

- **核心原則**: 原始卡號 (PAN) 與安全碼 (CVV) **絕對禁止**進入核心業務伺服器記憶體、資料庫或日誌系統.
- **CDE 網域極小化**:
  - 前端透過 PSP Hosted Fields / Elements SDK 或獨立隔離的 **PCI Tokenization Vault (獨立網路與 HSM/KMS 加密 CDE 網域)** 直接交換出代理憑證 (`pm_tok_xxx`).
  - 核心商業系統 DB 只保存 `pm_tok_xxx`、卡別、到期月年與末四碼, 將 95% 以上業務服務與工程師完全移出 PCI-DSS Level 1 稽核範圍.

---

## 3. Business Domain Deep Dive: Billing Account, C&S, Refund & Chargeback

從技術走向商業落地時, 錢包與支付閘道工程師必須精通四大業務域狀態與資金生命週期: **Billing Account (計費與商戶多科目帳務)**、**C&S (Clearing & Settlement 清結算)**、**Refund / Clawback (退款與逆向追償)** 與 **Chargeback / Risk (拒付爭議與 3DS2 風控)**.

### 3.1 Billing Account, Marketplace Split & FX Lock

1. **商戶計費帳戶四科目模型 (Merchant Billing Sub-Accounts)**:
   - 單一商戶不應只有一個餘額數字, 必須在複式帳本上拆分:
     - `PENDING_UNSETTLED`: 已授權/已請款但尚在銀行清算或 `T+N` 結算遲滯期內的資金 (不可提領).
     - `AVAILABLE_PAYOUT`: 已過清算確認且扣除通道費/保證金後, 可參與下期自動撥款的餘額.
     - `ROLLING_RESERVE`: 依風險等級預留 `5%–10%` 滾動保證金 (例如滾動凍結 `90` 天) 以吸收未來退款與拒付風險.
     - `FEE_PAYABLE / TAX_GST`: 平台抽成手續費、PSP 過帳費與應付稅額 (如新加坡 GST), 獨立入帳便於月結開票 (Invoicing) 與稅務稽核.
2. **Marketplace Split Payments (多方分帳與 PayFac 託管)**:
   - 一筆 `$100` 平台訂單可能拆為: 子商戶 A `$75` + 子商戶 B `$15` + 平台抽成 `$8` + 稅費 `$2`.
   - 所有拆帳明細必須作為**同一個 `journal_id` 下的多筆 `postings`** 寫入複式帳本, 保證 `SUM(split) == captured_amount` 且無 1 分錢捨入誤差 (餘數歸屬規則明確化, 例如 Remainder Allocation Rule).
3. **Multi-Currency FX 鎖匯與匯兌損益**:
   - 報價時產生帶過期時間 (`expires_at`, 如 60 秒或 15 分鐘) 的 `fx_quote_id` 鎖定匯率與 Markup.
   - 授權時匯率與清算時銀行實際入帳匯率若有差異, 必須顯式計入 **`FX_GAIN_LOSS`** 會計科目, 不可直接覆蓋原始交易本金.

### 3.2 Clearing & Settlement (C&S) 清結算與撥款軌道

1. **Authorization vs. Clearing vs. Settlement**:
   - **Authorization (即時授權)**: 凍結持卡人額度, 產生 Auth Code, 此時資金尚未實際跨行移動.
   - **Clearing (批次清算)**: 日切 (`Cut-off Window`) 後提交或接收卡組織/收單行 **Clearing File** (含實際 Interchange Fee、Scheme Fee、匯率與清算金額), 商戶帳務由 `PENDING_UNSETTLED` 轉入 `AVAILABLE_PAYOUT`.
   - **Settlement & Payout (資金撥款)**: 依 `T+0 / T+1 / T+N` 週期將資金透過銀行軌道 (`FAST`/`GIRO`/`PayNow`、`SEPA`、`ACH`、`SWIFT`) 撥付給商戶.
2. **Gross vs. Net Settlement (全額 vs. 淨額軋差結算)**:
   - **Gross Settlement**: 先全額撥付 `$100` 給商戶, 月底再另行向商戶開立 Invoice 收取 `$3` 手續費 (易產生商戶欠費呆帳風險).
   - **Net Settlement (主流風控做法)**: 在結算批次內執行軋差 (`Net Payout = Gross Captured - Refunds - Chargebacks - Fees - Rolling Reserve`), 只撥付淨額並自動產出對帳 Settlement Statement.
3. **Payout Failure & Bank Return Handling (撥款退票處理)**:
   - 銀行帳戶凍結或帳號錯誤可能導致 `T+2` 才收到銀行退票 (`R01/R03` Return). Payout 必須具備顯式 `PAYOUT_SENT -> PAYOUT_RETURNED` 補償流程: 收到退票立刻寫入紅沖分錄把款項退回商戶 `AVAILABLE_PAYOUT` 並暫停自動出金, 通知商戶更新銀行資料, 嚴禁重複打款.

### 3.3 Refund, Reversal, Clawback & Chargeback Lifecycle

| 逆向交易類型 | 發生時機與資金規則 | 關鍵工程與帳務處理 |
| --- | --- | --- |
| **Auth Reversal / Void** | 尚未進入 Clearing 切帳前取消 | 立即釋放凍結額度, 通常**免收通道手續費**; 不可與 Post-clearing Refund 混用同一接口 |
| **Partial / Full Refund** | 已 Clearing / Captured 後退回給買家 | 原子檢核 `refunded_minor + req <= captured_minor`; 明確區分 **MDR/Scheme Fee 是否退還** (多數收單行不退原交易手續費) |
| **Split Refund Clawback** | 平台型多方分帳訂單發生部分或全額退款 | 依原分帳比例計算各子商戶應返還金額 (`Clawback`); 若子商戶餘額不足則轉入 `NEGATIVE_BALANCE` 負餘額科目, 從後續進帳或 Rolling Reserve 優先扣抵 |
| **Chargeback / Dispute** | 持卡人向發卡行提出未授權或商品爭議 | 狀態機: `RETRIEVAL -> DISPUTE_OPEN -> REPRESENTMENT (提交物流/3DS 證據) -> WON / LOST`; 收到 `DISPUTE_OPEN` 立即從 `AVAILABLE/RESERVE` 圈存爭議款 + Dispute Fee; 監控商戶拒付率 `< 0.9%` 防卡組織罰款 |

### 3.4 Risk, 3DS2 & Merchant KYB Lifecycle

- **Merchant KYB & Tiered Settlement**: 依商戶行業風險碼 (`MCC`) 與 KYB 審查等級動態配置結算延遲 (`T+1` vs `T+7`) 與 `Rolling Reserve` 比例 (`0%` vs `10%`).
- **EMV 3-D Secure (3DS2) Frictionless vs. Challenge**: 結合交易金額、裝置指紋與發卡行風險評分決定是否申請 SCA 免驗證 (Frictionless) 以拉高 Conversion Rate, 同時透過 3DS2 Liability Shift 將部分欺詐拒付責任轉移給發卡行.

---

## 4. Java vs. Go 金流核心程式碼實作對照

### 3.1 Java (Spring Boot): 狀態機 CAS + 複式分錄原子寫入

```java
@Service
public class WalletLedgerService {
    private final WalletOrderRepo orderRepo;
    private final AccountRepo accountRepo;
    private final JournalRepo journalRepo;

    @Transactional(rollbackFor = Exception.class)
    public void captureFrozenFunds(
            String orderId, long expectedVer, String idemKey,
            long userFrozenAccId, long merchantSettleAccId, long amountMinor) {
        if (amountMinor <= 0) {
            throw new IllegalArgumentException("amountMinor must be positive");
        }

        // 1. 狀態機 CAS: 僅允許 FROZEN / CAPTURING -> CAPTURED, 攔截終態逆轉與併發重入
        int updated = orderRepo.compareAndSetStatus(
            orderId, List.of("FROZEN", "CAPTURING"), "CAPTURED", expectedVer
        );
        if (updated == 0) {
            throw new ConcurrentStateConflictException("Conflict order=" + orderId);
        }

        // 2. 寫入不可變複式憑證 (Unique Key 保冪等) + 兩筆借貸分錄 SUM = 0
        long journalId = journalRepo.insertIgnore(idemKey, "CAPTURE", orderId);
        journalRepo.insertPosting(journalId, userFrozenAccId, -1, amountMinor);
        journalRepo.insertPosting(journalId, merchantSettleAccId, +1, amountMinor);

        // 3. 確定性主鍵升序加鎖更新帳戶餘額, 消滅死鎖循環等待
        long firstId = Math.min(userFrozenAccId, merchantSettleAccId);
        long secondId = Math.max(userFrozenAccId, merchantSettleAccId);
        accountRepo.lockAndApplyDelta(firstId, firstId == userFrozenAccId ? -amountMinor : +amountMinor);
        accountRepo.lockAndApplyDelta(secondId, secondId == userFrozenAccId ? -amountMinor : +amountMinor);
    }
}
```

### 3.2 Golang: Gateway 冪等請求雜湊校驗 + Webhook Constant-Time HMAC 驗簽

```go
package gateway

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
	"errors"
	"math"
	"strconv"
	"time"
)

var (
	ErrIdempotencyConflict = errors.New("request in progress (409)")
	ErrPayloadMismatch     = errors.New("idempotency key reused with different payload (422)")
	ErrInvalidWebhookSig   = errors.New("invalid or expired webhook signature")
)

func PayloadHash(rawBody []byte) string {
	sum := sha256.Sum256(rawBody)
	return hex.EncodeToString(sum[:])
}

// VerifyWebhookHMAC 使用 Raw Body + Constant-Time Compare + 5 分鐘防重放時間窗
func VerifyWebhookHMAC(secret, rawBody []byte, tsHeader, sigHex string, now time.Time) error {
	tsSec, err := strconv.ParseInt(tsHeader, 10, 64)
	if err != nil {
		return ErrInvalidWebhookSig
	}
	if math.Abs(float64(now.Unix()-tsSec)) > 300 {
		return ErrInvalidWebhookSig
	}

	mac := hmac.New(sha256.New, secret)
	mac.Write([]byte(tsHeader))
	mac.Write([]byte("."))
	mac.Write(rawBody)
	expected := mac.Sum(nil)

	got, err := hex.DecodeString(sigHex)
	if err != nil || !hmac.Equal(expected, got) {
		return ErrInvalidWebhookSig
	}
	return nil
}
```

---

## 5. 跨職級系統設計與組織決策題庫 (Q1 – Q14, 含評分準則)

### Q1 [Junior] 貨幣金額精度與基本請款 API 冪等防呆
**問題**: 設計 `POST /v1/charges` 請款 API 時, 為什麼不能用 `float` / `double` 表示金額? 網路逾時重送同一筆請求該如何防重?
- **參考答案**:
  - 浮點數二進位無法精確表示十進位小數 (例如 `0.1 + 0.2 != 0.3`), 多筆分帳累加必生 1 分錢誤差導致對帳永遠不平; 全系統一律使用 `int64` / `BIGINT` 最小貨幣單位 (`minor units` + `currency` ISO 4217).
  - 請求強制帶 `Idempotency-Key`, 伺服器鎖定 `(merchant_id, idempotency_key)` 唯一索引, 確保重複網路重試只會執行一次實際扣款.
- **評分準則**:
  - **Strong Hire**: 講出 IEEE 754 精度問題、不同幣別小數位數差異 (USD 2 位 vs JPY 0 位) 與複合唯一鍵冪等保護.
  - **Red Flag**: 建議用 `double` 四捨五入或只在前端做按鈕防連點.

### Q2 [Junior / Mid] Payment Gateway 冪等鍵衝突檢查與 Webhook 安全防禦
**問題**: 實作對外 `POST /v1/payments` 扣款 API 與接收第三方 PSP Webhook 回調端點時, 怎麼設計 `Idempotency-Key` 防止金額被篡改重送? 又該如何防禦偽造 Webhook 與亂序重複投遞?
- **參考答案**:
  - **API 冪等與 Payload 綁定**: 鎖定 `(merchant_id, idempotency_key)` 並儲存 `request_hash` (SHA-256). 同 Key 且同 Hash 直接重播首次回應; 處理中回 `409`; 同 Key 但 `request_hash` 不同 (例如改了 `amount` 或 `currency`) 直接回 `422 Unprocessable Entity` 攔截.
  - **Webhook 防禦**: 以 Raw Body 驗證 `HMAC-SHA256` 簽章並使用 Constant-time comparison (`hmac.Equal` / `MessageDigest.isEqual`) 防時序攻擊, 配合 Timestamp 窗口 (<= 5 分鐘) 擋重放. 消費端以 `event_id` 唯一鍵去重, 並對業務單據執行狀態機 CAS 防止 `refunded` 被遲到的 `captured` 事件逆轉覆蓋; 永久失敗入 DLQ 待查.
- **評分準則**:
  - **Strong Hire**: 提出 `request_hash` 綁定冪等鍵, Constant-time 驗簽, 時間窗防重放與狀態機防亂序逆轉.
  - **Red Flag**: 只檢查 `idempotency_key` 存在卻忽略 Payload 變更, 或用 `==` 比對簽章.

### Q3 [Mid] Auth / Capture / Void / Refund 狀態機與部分退款邊界
**問題**: 用戶預授權 `$100`, 商家實際請款 `$80`, 之後用戶分兩次申請退款 `$50` 與 `$40`, 系統該如何設計狀態機與並行控制避免退超過 `$80`?
- **參考答案**:
  - Auth (`$100`) -> Partial Capture (`$80`, 同時或結單後自動 Void 剩餘 `$20` 圈存額度).
  - 維護單據 `captured_amount = 8000`, `refunded_amount = 0` 與 `version`. 每次退款在 DB 交易內執行條件更新: `UPDATE orders SET refunded_amount = refunded_amount + ?, version = version + 1 WHERE order_id = ? AND refunded_amount + ? <= captured_amount AND version = ?`, 第二筆 `$40` 會因 `5000 + 4000 > 8000` 被原子拒絕.
- **評分準則**:
  - **Strong Hire**: 區分 Auth 上限與 Captured 金額, 用單條原子條件 UPDATE 擋掉併發超退.
  - **Red Flag**: 先 `SELECT refunded_amount` 在應用層相加再 `UPDATE` (TOCTOU 競態超退漏洞).

### Q4 [Senior] 錢包熱點帳戶鎖競爭 (Hot Account Lock Contention)
**問題**: 大促期間平台手續費戶與頭部商家帳戶每秒數萬筆入帳導致 MySQL 單行鎖死結超時, 怎麼突破單行鎖上限並同時保證帳實一致?
- **參考答案**:
  - 單純加大連線池或 `SELECT ... FOR UPDATE` 只會把 DB 打死. 解法一: **Balance Sub-bucketing** (把單一熱點戶拆成 `N` 個子桶, 依 `hash(order_id) % N` 寫入把鎖競爭分散 `N` 倍). 解法二: **Batch Ledgering** (交易明細先 Append-Only 寫流水或分區 MQ, 非同步背景 Worker 按帳戶每百毫秒批次合併加總更新總餘額).
  - 搭配確定性主鍵升序加鎖 (`ORDER BY account_id ASC`) 避免多方交易死鎖, 並以 `T+0` / `T+1` 對帳確保彙總與明細永遠吻合.
- **評分準則**:
  - **Strong Hire**: 清楚給出 Sub-bucketing 與 Batch Ledgering 取捨 (即時可見性 vs 吞吐量) 及多帳戶加鎖排序.
  - **Red Flag**: 企圖用 Redis 單純算總額不落帳本, 或靠單行樂觀鎖無限重試硬扛萬級 QPS.

### Q5 [Senior] RPC Read Timeout 未知態 (Unknown State) 與重試風暴防禦
**問題**: 呼叫下游帳務服務凍結/解凍資金或呼叫外部 PSP 請款時遇到 `3%` 的 Read Timeout, 該怎麼設計狀態機與補償機制?
- **參考答案**:
  - Read Timeout 屬於 **Unknown State**, 嚴禁直接判失敗回滾或 Release 解凍. 單據必須留在中間態 (`CAPTURING` / `RELEASING`), 由獨立補償 Worker 帶**同一組冪等鍵**執行「**非同步回調為主 + 有限次數指數退避 + Jitter 主動查詢為輔**」.
  - 同步層設嚴格 Retry Budget / 熔斷器防止 Retry Storm 把下游已經很慢的 DB 行鎖打到全線雪崩; 超過重試視窗轉入對帳人工處置.
- **評分準則**:
  - **Strong Hire**: 守住 Timeout 不可直判失敗底線, 並能說明同步重試如何放大行鎖競爭形成雪崩.
  - **Red Flag**: Timeout 直接發反向解凍補償 (造成雙倍出款資損) 或同步迴圈無限重試.

### Q6 [Senior] Double-Entry Ledger 複式記帳模型與紅沖調帳
**問題**: 為什麼高精準度錢包必須採用複式記帳 (`accounts` / `journal_entries` / `postings`) 而不能只維護一張 `user_wallet(user_id, balance)`?
- **參考答案**:
  - 單一餘額表無法回答「錢從哪裡來、往哪裡去」, 一旦發生併發蓋寫或 Bug, 事後無法稽核追溯.
  - 複式記帳拆為三表: 帳戶表、憑證表與 Append-Only 分錄表, 強制單一 Journal 內 `SUM(debit) == SUM(credit)`. 每一分錢的進入與離開都有對手科目 (Available / Frozen / Clearing / Fee / Merchant), 調帳只能補寫反向紅沖憑證, 歷史軌跡永遠不可篡改.
- **評分準則**:
  - **Strong Hire**: 講清資金守恆不變量與 Append-Only 紅沖設計, 並知道分錄膨脹後的歸檔/分區與快照彙總策略.
  - **Red Flag**: 允許直接 `UPDATE postings` 或 `UPDATE user_wallet SET balance = balance - x` 而不留不可變憑證.

### Q7 [Staff] Multi-PSP 智能路由中台與秒級故障熔斷切換
**問題**: 公司擴展多國市場串接 Stripe, Adyen 與多間本地收單行 (LPM), 如何設計 Multi-PSP Smart Routing 在費率、授權成功率與通道故障之間動態最佳化?
- **參考答案**:
  - Gateway 透過統一 ACL 隔離各家 PSP 差異; Smart Router 依「通道 MDR 費率」、「近 5-15 分鐘滑動視窗 Auth Rate」、「BIN 發卡國/幣別親和性」計算加權評分, 同時保留 `5%` Shadow / Canary 流量探測備援通道健康度.
  - 每個 PSP 配獨立 **Circuit Breaker** (監控 5xx 與 Timeout 率); 觸發熔斷時新請求秒級切流至備援通道, 但**進行中的未知態交易仍必須對原 PSP 查詢收斂** (不可對新 PSP 重送同一筆可能已成功的交易造成重複扣款!).
- **評分準則**:
  - **Strong Hire**: 關鍵點在「熔斷切換只針對新意圖, 已發出但 Timeout 的未知態絕對不可改路由重送給另一家 PSP」.
  - **Red Flag**: 收到 PSP A Timeout 後直接路由給 PSP B 重刷一次 (必生雙重扣款客訴與拒付).

### Q8 [Staff] T+0 流式 + T+1 批次三方自動化對帳與止損系統
**問題**: 系統日處理千萬筆交易與數十萬筆跨境清算, 怎麼設計自動化對帳系統? 發現對帳不平 (Diff) 時第一步該做什麼?
- **參考答案**:
  - 採雙層三方核對: **T+0 流式對帳**每分鐘比對「業務訂單狀態聚合金額 / 錢包凍結餘額 / 複式分錄 postings」及時抓出狀態機漏單; **T+1 批次對帳**日切拉取外部 PSP/銀行清算檔, 解決跨日切帳時區差 (In-Flight 緩衝窗) 後做逐筆狀態與手續費核對.
  - **止損鐵律**: 發現 Diff 優先自動掛起問題訂單與對應帳戶出金權限並發 P0 告警, 僅對明確超時且安全可驗證的中間態執行自動補償.
- **評分準則**:
  - **Strong Hire**: 考慮時區日切 In-Flight 交易、三方資料源互證及 Diff 優先凍結止損.
  - **Red Flag**: 只比「當日總金額加總」而不比逐筆狀態, 或發現差額不先凍結出金就自動補錢.

### Q9 [Staff] 跨區域合規落地與多幣別錢包 Home-Region 分片架構
**問題**: 平台同時服務歐洲、新加坡與美洲用戶並受當地資料落地合規要求, 如何設計錢包跨區高可用而不被跨洲延遲拖垮?
- **參考答案**:
  - 嚴禁跨大洲分散式交易或同步雙寫 (`100-200 ms` RTT 會打死高併發). 依用戶歸屬區或 `fiat_currency` 切分 **Home Region**, 同城多 AZ 同步複製保 `RPO = 0`.
  - 跨區匯出/清算走非同步結算與最終一致性事件, 並透過明確的 Data SDLC 控管 PII 與跨區資料遷移粒度 (支援單用戶級漸進換區與可回滾驗證).
- **評分準則**:
  - **Strong Hire**: 提出 Home Region 分片、同城同步 vs 跨洲非同步邊界與可回滾遷移粒度.
  - **Red Flag**: 提議架設橫跨歐亞美的同步 Paxos/2PC 全球單一帳本庫.

### Q10 [Principal / Director] Build vs. Buy PSP Orchestrator 與 PCI-DSS / 全球牌照邊界
**問題**: 組織準備把支付架構升級為全球多通道中台: 團隊爭論是否該從零自研卡號 Vault 與全球卡組織收單直連, 還是整合現成 PSP 與第三方 Vault? 身為 Principal / Director 你如何界定技術與合規投資邊界?
- **參考答案**:
  - **PCI-DSS Scope Minimization**: 自建並維持全網域 PCI-DSS Level 1 (HSM, QSA 年度稽核, 網路實體隔離) 成本極高且會拖慢 95% 業務研發. 優先採用 **Tokenization Vault (隔離極小化 CDE 或 PSP Hosted Fields)** 確保原始 PAN/CVV 永不進主業務 DB 與日誌.
  - **Build vs. Buy 投資邊界**: **Buy** 各地監理牌照與卡組織 (Visa/Mastercard) ISO 8583 收單直連 (交給 Stripe / Adyen / 本地持牌 PSP); **Build** 自身掌握的 **Payment Orchestration ACL, 路由策略, 複式帳本與對帳平台** — 既避免單一 PSP 費率與宕機鎖定, 又不盲目重造高合規門檻的收單輪子.
- **評分準則**:
  - **Strong Hire**: 清楚計算 PCI CDE 縮減帶來的工程交付槓桿, 且精準切分「買牌照/收單」vs.「建編排/帳本控制面」.
  - **Red Flag**: 低估 PCI QSA 與牌照門檻要把 PAN 存主業務 MySQL, 或反之把整個核心帳務狀態鎖死在單一 PSP 內.

### Q11 [Senior - Billing & Refund] Marketplace 多方分帳退款回沖 (Clawback) 與子商戶負餘額處理
**問題**: 平台訂單 `$100` 已分帳並結算給子商戶 A (`$80`)、平台手續費 (`$20`), 一週後買家申請全額退款 `$100`, 且子商戶 A 的錢包可用餘額已提領歸零 (`$0`). 系統與帳本怎麼處理才不會卡住買家退款也不會讓帳本不平?
- **參考答案**:
  - 買家退款體驗與內部資金追償必須解耦: 確認符合退款規則後, 先由平台自有備付金 / Clearing 墊付帳戶出款 `$100` 給買家 (保障買家端不延遲), 並在複式帳本記錄子商戶 A 的 **`NEGATIVE_BALANCE` / 應收追償科目 (`-$80`)** 與平台手續費退還/承擔科目 (`-$20`).
  - 同時觸發三層自動追償策略: (1) 優先從子商戶 A 的 `ROLLING_RESERVE` 保證金劃扣; (2) 凍結出金並對子商戶 A 未來新訂單的 `PENDING -> AVAILABLE` 結算款自動抵扣; (3) 超過寬限期未補平轉入催收/法務流程.
- **評分準則**:
  - **Strong Hire**: 守住複式帳本 `SUM(debit) == SUM(credit)` (用平台墊付/負餘額應收科目平衡), 且兼顧買家體驗與 Rolling Reserve 自動抵扣.
  - **Red Flag**: 因為子商戶餘額為 `$0` 就拒絕買家合法退款, 或直接把商戶餘額改為負數而不記錄墊付對手科目.

### Q12 [Staff - C&S] Clearing & Settlement 切帳視窗、Netting 軋差與銀行退票 (Payout Return)
**問題**: 設計跨國商戶的每日 Clearing & Settlement (C&S) 結算引擎時, 如何處理跨時區 Cut-off 邊界訂單, Gross vs. Net Netting, 以及銀行撥款 `T+2` 才回報帳號錯誤退票 (`Payout Return`) 的補償?
- **參考答案**:
  - **Cut-off 確定性批次快照**: 每個 Settlement Batch 鎖定明確的 `clearing_cutoff_at` 與冪等 `batch_id`, 嚴格只納入截至切帳前已進入 `CLEARED` 的明細 (遲到交易自動歸入下一期 `batch_id`, 確保同筆明細絕不跨批重複結算).
  - **Netting 軋差**: 以 SQL/Batch 原子加總當期 `Captured - Refunds - Chargebacks - Fees - ReserveHold + ReserveRelease`, 若 Net 金額 `> 0` 才產生單筆 Payout 指令寫入 `PAYOUT_PENDING` 並發往 `FAST/SEPA/ACH` 軌道.
  - **Payout Return 退票**: 絕不靜默重試打款給同一個錯誤帳號; 收到銀行退票後 CAS 轉為 `PAYOUT_RETURNED`, 寫入紅沖分錄將資金全額退回商戶 `AVAILABLE_PAYOUT` 並標記銀行卡為 `INVALID` 等待商戶更新.
- **評分準則**:
  - **Strong Hire**: 提出 Batch 切帳冪等隔離、Netting 公式與退票自動紅沖停付機制.
  - **Red Flag**: 用 `NOW()` 動態撈取未鎖定批次的交易做結算 (必發生漏單或重複打款), 或退票後自動無限重試出金.

### Q13 [Staff - Dispute] Chargeback 爭議處理生命週期與 Rolling Reserve 風險聯動
**問題**: 當發卡行傳來一筆 `$500` 的 Chargeback 通知時, Payment Gateway 與帳務系統應該立即觸發哪些自動化動作? 什麼情況下應該做 Representment 抗辯?
- **參考答案**:
  - 收到 `DISPUTE_OPEN` Webhook/檔案通知後, 狀態機建立不可變 Dispute 單並立即對商戶執行**兩筆強制圈存**: 爭議本金 (`$500`) + 卡組織爭議處理費 (Dispute Fee), 優先從 `AVAILABLE_PAYOUT` 扣款, 不足則動用 `ROLLING_RESERVE` 或轉 `NEGATIVE_BALANCE`.
  - 自動收集結構化抗辯證據 (3DS2 ECI/CAVV 驗證紀錄、AVS/CVV 匹配結果、IP/裝置指紋、物流簽收單與退款政策紀錄), 評估「預期勝訴率 × 金額 > 人工與仲裁成本」才提交 Representment; 若商戶月拒付率逼近 `0.9%` 門檻, 自動調高其 `Rolling Reserve %` 或切為強制 3DS2 Challenge.
- **評分準則**:
  - **Strong Hire**: 講清即時圈存、3DS2 Liability Shift 證據鏈與拒付率閾值聯動風控.
  - **Red Flag**: 等 45 天抗辯失敗才扣商戶款 (屆時商戶早就捲款跑路).

### Q14 [Staff / Principal - FX & Billing] 跨幣別報價鎖匯 (`fx_quote_id`) 與匯兌損益入帳
**問題**: 商家以 `SGD` 定價 `$100`, 美國買家選擇以 `USD` 結帳, Gateway 鎖定報價 `1 SGD = 0.74 USD`, 但兩天後卡組織實際以 `0.735` 清算入帳. 複式帳本該怎麼記帳才不會對不平?
- **參考答案**:
  - 在多幣別複式帳本中, **單一 Journal 的借貸平衡必須在「同一幣別內」各自成立 (`SUM(debit_ccy) == SUM(credit_ccy)`)**, 跨幣別轉換一律透過 **`FX_POSITION / FX_CLEARING` 過橋科目**銜接兩種幣別分錄.
  - 報價時產生帶 TTL 的 `fx_quote_id` (`guaranteed_rate`), 當兩天後實際銀行清算匯率 (`0.735`) 與鎖定匯率 (`0.74`) 出現差額時, 差額部分精確計入 **`FX_GAIN_LOSS` (平台匯兌損益科目)**, 確保商戶應得 `SGD 100` 不受匯率波動侵蝕且兩邊幣別帳本皆完美試算平衡.
- **評分準則**:
  - **Strong Hire**: 知道單一幣別內借貸必須各自守恆、使用 FX Position 過橋科目並顯式入帳 `FX_GAIN_LOSS`.
  - **Red Flag**: 在同一筆 Journal 混用 SGD 和 USD 數值直接加減, 導致會計試算表永遠無法平帳.

---

## 6. Resume 錨點「Grill-Me」自我深挖題庫 (G1 – G6)

以下問題模擬資深 Staff / Principal / EM 面試官針對 [Resume.md](../../resume/Resume.md) 實戰經歷的連續追問, 務必守住誠實邊界且不洩漏未公開內部細節.

### G1. [多年期路線圖] ByteDance 錢包從 EU 資料遷移到跨 DC 備援的 6 階段演進
- **追問**: "你提到把'資料落在哪裡'從一次性搬遷變成平台屬性, 最後把維護成本降了 2 個職等. 一開始為什麼不直接做成通用平台? 這 3 年多你刻意妥協了什麼?"
- **強答結構**:
  1. **承認第 1 年是刻意短期解**: 面對不可談判的歐盟合規死線, 容許各服務各自接搬遷通道是準時交付的務實取捨.
  2. **粒度降維先控風險**: 第 2 階段把全球換區從服務級停機搬家降為單用戶漸進可回滾換區, 在合規最終一致性下壓低爆炸半徑.
  3. **升格 Data SDLC 與收斂還債**: 第 3-6 階段將規則寫進 Data SDLC 讓其他業務線自願接入 (無職權影響力), 並把歷史一次性通道收斂成單一跨 DC 傳輸與交易備援, 量化省下 2 個職等人力維護成本.

### G2. [熱點分片與壓測] ~5M QPS 與資源受限下以 ~50% 擴容扛住 2x 流量壓測
- **追問**: "單 DC 流量翻倍 (2x) 為什麼只擴容 ~50% 就能扛住並守住 `99.99%` SLO? 錢包資料層的熱點分片是怎麼取捨的?"
- **強答結構**:
  - 擴容先解結構瓶頸而非線性堆機器: 調整分片策略 (常態依 `user_id` 分片保單用戶交易本地化, 遇特殊熱點場景切換依 `order_id` 分片散打鎖競爭), 消除 Go 熱路徑多餘 RPC 與記憶體逃逸配置, 精準校準連線池與背壓限流防止 Retry Storm.
  - 誠實補充 SLO 邊界: `99.99%` 可用性涵蓋正常與單組件故障, 僅單個資料中心基礎設施全毀除外.

### G3. [資金安全與自動化對帳] 面對 Read Timeout 重試風暴與對帳 Diff 的實戰處置
- **追問**: "你在履歷提到錢包交易一致性與對帳. 當下游發生 Read Timeout 或 MQ 重複投遞時, 系統怎麼防止誤解凍或雙重出款?"
- **強答結構**:
  - 講架構機制形狀 (不洩漏內部系統名): 寫入路徑採顯式狀態機 CAS + 唯一冪等鍵; 遇到 Read Timeout 未知態嚴禁直判失敗解凍, 停在中間態交由補償 Worker 採回調為主 + 有限退避查詢收斂; 下游 `100k QPS` MQ 依業務鍵保序並作 Consumer 去重; 最終由自動化對帳兜底, 發現 Diff 優先掛起異常單與出金止損, 僅對安全可驗證中間態補償.

### G4. [技術領導與共用框架] Change Healthcare 5 人 Tech Lead 與共用安全框架設計
- **追問**: "你在 Change Healthcare 開發了共用 EventBus, Secret Manager plugin 和 AWS Lambda 框架. 在金流或企業平台團隊裡, 如何避免共用框架變成阻礙迭代的過度封裝?"
- **強答結構**:
  - 觸發動機是消滅重複膠水碼與 Fortify / KMS 安全漏洞. 設計守「薄抽象 (Thin Abstraction)」與「逃生門」, 把 JWT unsubscribe 與 KMS 密鑰管理內建進框架預設值, 並透過團隊 Code Review 共識 (`30+` 場面試與審查標準) 讓大家用得比自己寫更安全省事.

### G5. [誠實邊界] 面試 Payment Gateway / Staff 角色時, 如何定位 PCI-DSS 與卡組織直連經驗?
- **追問**: "我們這個 Payment Platform 職缺涉及全球多 PSP 整合與 PCI 合規, 你過去在 ByteDance 主要是錢包資料層, 對 Payment Gateway 與 PCI-DSS 實務有多深?"
- **強答結構 (誠實不誇大)**:
  - **直接對位核心共通點**: 錢包資料層與 Payment Gateway 在「`int64` 精度、冪等狀態機 CAS、Read Timeout 未知態補償、熱點分片、Multi-Region 容錯與 T+0/T+1 對帳」上是完全共通的真戰經驗 (`~5M QPS` / `99.99%` SLO).
  - **守住誠實邊界**: 明確說明過去未主導過 PCI-DSS QSA 官方外部稽核簽證, 也未直接寫過 Visa/Mastercard ISO 8583 收單直連; 因此在 Gateway 架構設計上會採「Tokenization Vault 隔離 CDE 縮小稽核範圍 + 統一 ACL 編排持牌 PSP」務實落地.

### G6. [雙語技術選型] 建置新世代 Wallet Ledger 與 Payment Gateway 時, 選 Go 還是 Java?
- **追問**: "你有 12+ 年 Go (`Kitex/gRPC`) 與 Java (`Spring Boot/Batch/Data`) 雙語經驗. 如果要從零建置新支付平台, 你怎麼選語言?"
- **強答結構**:
  - 依子系統性質與團隊結構務實拆分, 不陷入語言宗教:
    - **Payment Gateway / 高併發 Router / Webhook Dispatcher**: 傾向 **Go** — 冷啟動快、記憶體佔用低、顯式錯誤與輕量 Goroutine 極適合大量外部 PSP HTTP/gRPC IO 與背壓熔斷.
    - **複雜清結算引擎 / T+1 對帳 Batch / 多維計費**: 傾向 **Java (Spring Boot / Spring Batch)** — 事務邊界框架與團隊生態成熟, 長期維護複雜商業與會計規則穩健.
  - 跨語言不變的核心永遠是狀態機 CAS、複式分錄恆等式、Timeout 邊界與全鏈路可觀測性.
