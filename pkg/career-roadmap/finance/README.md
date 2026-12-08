# Finance & Quant Bridge Career Roadmap (SG Markets · CFA · Asset Mix)

以 [Resume.md](../../resume/Resume.md) 與 [JD Library](../../resume/jd/README.md) 為工程事實基準, 整合 **CFA Level 1/2 技術結合路線、新加坡百萬資產與高薪衝刺計劃 (Financial Mix Growth)、IBF-STS / SRS / CPF 稅務優化, 以及 30 天新加坡金融市場大師課表**, 建立從資深後端/錢包工程師 (`Senior`) 橋接至 **Quant Fund / 投資銀行 / 財富科技與多資產策略 (`Junior -> Director` 金融技術能力 + 個人資本複利)** 的雙引擎實戰路線圖.

- [互動式網頁版 (index.html)](index.html)
- [深度量化金融、CFA 數理與法規實戰指南 (guide.md)](guide.md)

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

> 依據 [Resume.md](../../resume/Resume.md) 與 [jd_role_map.md](../../resume/docs/tutorials/jd_role_map.md): 本路線圖整合「已驗證的工程履歷」與「個人金融證照/資產轉型計劃」, 兩者清楚區分「已掌握的工程戰力」與「尚在學習/目標中的金融資格與薪酬標的」.

### 1.1 可直接兌現的工程優勢 (Direct Leverage from Resume.md)

| 履歷事實 | 對應金融 / 量化系統價值 | 目標對位角色 |
| --- | --- | --- |
| ByteDance 錢包資料層 (~`5M QPS` 全球 / `99.99%` SLO / 對帳一致性 / 熱點分片) | 資金清算、帳實核對、券商/銀行高可用核心系統、高併發交易資料層 | Banking Core / Wealth Tech / Trading Platform |
| `12+` 年 Go (`Kitex/gRPC`) + Java (`Spring Boot/Batch/Data`) 雙語 | 低延遲元件原型 (Go `noscan`/SoA) 與投行/主權基金企業級交易平台 (Java) | Quant Dev / Investment Bank Tech / GIC / MAS |
| Change Healthcare `5` 人 Tech Lead + 共用框架 + `~100` 場面試 | 跨部門技術規範制定、合規稽核對齊與工程團隊交付領導 | Lead / VP / Staff Engineer |

### 1.2 誠實邊界 (Do Not Claim)

- **CFA 與金融牌照狀態**: `CFA Level 1` / `Level 2`、SMU Value Investing 課程與 MAS/VCC 基金管理實務屬於**本路線圖的學習與考試規劃目標**, 在未正式通過考試前不可於履歷或面試宣稱已持證.
- **投資回報與薪酬目標屬個人規劃假設**: 本頁中「目標月薪 `S$30,000+`」、「總包 `S$500k-S$700k`」、「資產 `S$550k+` / `S$1M`」與「`12%+` 股票成長」均為個人財務衝刺計劃假設與目標值, 並非已實現歷史數據或市場保證.
- **低延遲/量化研究邊界**: 過去為高流量錢包資料層而非前台 Alpha 策略或 FPGA/DPDK 生產實戰 (見 [HFT 路線圖](../hft/README.md) 誠實邊界).

---

## 2. CFA Level 1 高頻考點 × 技術深度研究矩陣

將 CFA 金融理論直接轉譯為資深工程師的系統設計護城河, 避免流於純背誦:

| 技術維度 | 深度研究方向 (Deep Dive) | CFA / 金融對應脈絡 | 工程與交易應用場景 |
| --- | --- | --- | --- |
| **市場微觀結構** | 訂單流毒性 (`Order Flow Toxicity`, **VPIN**) | Quantitative Methods / Derivatives & Market Efficiency | 偵測知情交易者單邊失衡流, 防止做市商在高頻報價中被惡意套利 (Adverse Selection) |
| **分散式帳本** | `L2/L3 Scaling` 方案與金融結算 (Atomic Settlement) | Alternative Investments / FinTech / TradFi Digitalization | 結合錢包對帳與鏈上架構, 研究 TradFi `T+1/T+2` 結算數位化、代幣化資產與 RWA 清算 |
| **隨機微積分** | 伊藤引理 (**Ito's Lemma**) 與期權定價 (Black-Scholes-Merton) | Derivatives 定價核心 (`CFA L2` 之後核心數學基礎) | 推導幾何布朗運動下衍生品價格動態、Delta/Gamma/Vega 避險與風險計算引擎 |
| **系統架構** | **Kernel Bypass (`DPDK` / `ef_vi`)** 與 **FPGA** 硬體卸載 | 交易執行品質 (Best Execution) 與微秒級延遲預算 | 消除 Kernel TCP/IP 拷貝與上下文切換, 追求微秒 (`µs`) 級確定性下單與風控檢查 (見 [HFT 指南](../hft/guide.md)) |

---

## 3. Financial Mix Growth: SGD 百萬資產與高薪衝刺計劃

核心邏輯: **「用技術優化金融、用節稅保護資產、用學習實現跳槽」** (以新加坡 PR 資格搭配 [IBF-STS](https://www.ibf.org.sg/home) 培訓補貼 `50–70%`、SRS 與 CPF 稅務盾牌).

### 3.1 三階段衝刺藍圖 (0 – 24 個月)

#### 第一階段: `0 - 6 個月` (資產重組與利差套利 — Asset Rebalancing & Arbitrage)
`目標`: 優化 `S$400k` 既有現金流結構, 啟動金融知識與稅務配置轉型.
- **銀行端 (Banking)**:
  - [x] **削減 (Prune)**: 撤出 UOB Stash (`S$100k`, 2026 年環境利率不具競爭力).
  - [ ] **重組 (Rebalance)**: 將該 `S$100k` 透過 DBS Vickers 或美股券商, 分批 (`DCA`) 配置 Apple (`AAPL`) 與 Google (`GOOGL`).
  - [x] **激活 (Activate)**: 在 DBS Multiplier 設定每月 `S$100` 的 Invest-Saver (`Amova STI ETF - G3B`), 確保激活 `2.1%+` 加成利率.
- **學習端 (Learning)**:
  - [ ] **報名 (Register)**: 報名 2026 年 8 月 `CFA Level 1` 考試, 申請 [IBF-STS](https://www.ibf.org.sg/home) 補貼 (新加坡 PR 可報銷約 `50-70%` 費用).
  - [ ] **短期課程 (Short Course)**: 週末參加 SMU Academy 的 `Value Investing` (價值投資) 課程, 建立基本面分析 (Fundamental Analysis) 思維.
- **稅務端 (Tax)**:
  - [ ] 開立 **SRS (退休輔助計劃)** 帳戶並存入 `S$15,300` (新加坡公民/PR 年度免稅額上限), 直接節省約 `S$3,000` 現金稅款.

#### 第二階段: `6 個月 - 1 年` (能力認證與資產爆發 — Certification & Growth)
`目標`: 完成 CFA L1 認證並交付量化開源作品, 總資產衝刺目標 `S$550k+`.
- **學習與技術結合 (Learning & Tech Integration)**:
  - [ ] **考證 (Exam)**: 參加並通過 `CFA Level 1`, 取得進入 HFT / Quant Fund / 資產管理科技團隊的金融語言門票.
  - [ ] **技術結合 (GitHub Portfolio)**: 在 GitHub 發布以 **Golang** 撰寫的「低延遲訂單匹配引擎 (Low Latency Matching Engine)」或「量化回測框架 (Backtesting Framework)」, 展示零分配/高併發技術與金融邏輯結合能力.
- **資產與稅務端 (Assets & Tax)**:
  - [ ] **儲蓄紀律 (Savings)**: 維持高儲蓄率, 一年目標新增儲蓄約 `S$120,000` (扣除開銷).
  - [ ] **複利追蹤 (Appreciation)**: 追蹤核心持股 (`AAPL/GOOGL`) 與高息銀行帳戶收益, 總資產目標從 `S$400k` 推進至 `S$550k - S$580k` 區間.
  - [ ] **稅務申報 (Tax Filing)**: 於 2027 年 4 月 IRAS 報稅季, 申報 `SRS` 與 `CPF SA Top-up` 減免.

#### 第三階段: `1 年 - 2 年` (職級躍遷與百萬目標 — Career Pivot & Million Goal)
`目標`: 挑戰月薪 `S$30,000+` (`Total Comp S$500k–S$700k`), 總資產推進 `S$850k–S$950k` 逼近 `S$1M`.
- **職業端 (Career Pivot)**:
  - [ ] **跳槽目標 (Target Firms)**: 鎖定頂尖量化與做市商 (如 `Citadel Securities`, `Jump Trading`, `Wintermute` 等), 以「`CFA L1 + Golang 專家 + 大規模錢包/Crypto 經驗`」衝刺底薪 `S$30,000–S$35,000/月` 與績效獎金前台團隊.
- **學習端 (CFA Level 2)**:
  - [ ] 攻克 `CFA Level 2`, 深化資產估值 (Equity/Fixed Income/Derivatives Valuation) 與 `Quantitative Analysis`.
- **資產端 (Compounding Milestone)**:
  - [ ] 兩年累積儲蓄 (`~S$250k`) + 初始資金 (`S$400k`) + 投資收益與獎金目標 (`~S$150k+`), 合計總資產 (現金 + 股票 + CPF) 目標挑戰 `S$850,000 – S$950,000`.

### 3.2 里程碑總覽 (Milestone Summary)

| 時間點 | 關鍵動作 (Key Action) | 預期成效 (Target / Expected Result) |
| --- | --- | --- |
| **現在 (Now)** | 買入 `AAPL/GOOGL` (DCA), 設定 DBS Multiplier (`G3B`) | 爭取長期股權增值 + `2.1%–2.4%` 級距銀行利息 |
| **3 個月後** | 完成 IBF / SMU 基本面分析課程 | 建立財報解讀、自主選股與風險控管能力 |
| **6 個月後** | 存滿 `SRS (S$15,300)` 與 `CPF SA Top-up` | 預估減少 `S$4,000 – S$5,000` 所得稅支出 |
| **1 年後** | 通過 `CFA Level 1`, 更新 GitHub Go 撮合/回測專案 | 強化進入 HFT / 量化基金 / 投行前台面試門票 |
| **2 年後** | 入職月薪 `S$30k+` 核心職位 + 推進 `CFA L2` | 年總包挑戰 `S$400k–S$700k`, 總資產逼近 `S$1M` |

---

## 4. 新加坡金融市場 30 天大師課表 (Day 1 – Day 30)

### 第一階段: 金融基礎與銀行運作 (Day 1 – Day 7)
`目標`: 掌握新加坡金融體系架構與合規基礎.
- [ ] **Day 1 — 新加坡金融管理局 (MAS) 與監管框架**: 掌握 `MAS` 角色, 以及《證券及期貨法令》(`SFA`) 與《財務顧問法令》(`FAA`).
- [ ] **Day 2 — 零售與企業銀行操作 (Banking Operations)**: 掌握 `CPF` 投資計畫 (`CPFIS`) 與 Current / Savings 帳戶清算運作.
- [ ] **Day 3 — 洗錢防制與客戶盡職調查 (AML / KYC)**: 熟悉 `AML` 交易監控、可疑交易通報 (`STR`) 與 `KYC/CDD` 審查流程.
- [ ] **Day 4 — 保險市場基礎 (Insurance Foundations)**: 區分人壽 (`Life`) 與一般險 (`General`), 拆解投連險 (`ILPs`) 費用與結構.
- [ ] **Day 5 — 固定收益與債券市場 (Fixed Income & Bonds)**: 新加坡政府債券 (`SGS`)、儲蓄債券 (`SSB`)、T-Bills 殖利率與存續期間.
- [ ] **Day 6 — 金融衍生品入門 (Derivatives Basics)**: 期權 (`Options`)、期貨 (`Futures`) 與差價合約 (`CFDs`) 損益與保證金機制.
- [ ] **Day 7 — 第一週複習與新加坡金融生態圖**: 比較本地三大銀行 (`DBS`, `OCBC`, `UOB`) 零售與財管護城河.

### 第二階段: 股票市場與證券投資 (Day 8 – Day 15)
`目標`: 深入研究 `SGX`, 掌握基本面與技術分析.
- [ ] **Day 8 — 新加坡交易所 (SGX) 生態系統**: 掌握中央託管帳戶 (`CDP`) 與券商交易帳戶的結算連結.
- [ ] **Day 9 — 房地產投資信託 (`S-REITs`) 專題**: 評估 `DPU`、Gearing Ratio (MAS 槓桿上限)、`WALE` 與利率敏感度.
- [ ] **Day 10 — 基本面分析 (Fundamental Analysis)**: 解讀三大報表 (`Balance Sheet`, `P&L`, `Cash Flow`), `ROE`, `ROIC` 與自由現金流.
- [ ] **Day 11 — 技術分析基礎 (Technical Analysis)**: `Candlestick Charts` K 線結構、支撐與壓力 (`Support & Resistance`) 與成交量確認.
- [ ] **Day 12 — 移動平均線與指標 (Indicators)**: 實作與理解 `SMA/EMA`、`RSI`、`MACD` 與 `Bollinger Bands` 適用市況.
- [ ] **Day 13 — ETF 與藍籌股**: 研究海峽時報指數 (`STI`) 成份股權重與 `G3B`/`ES3` ETF 追蹤誤差.
- [ ] **Day 14 — 風險管理與倉位控制 (Position Sizing)**: 止損紀律 (`Stop Loss`)、風險收益比與凱利/固定風險比例倉位控管.
- [ ] **Day 15 — 模擬實戰交易 (Paper Trading)**: 使用模擬盤驗證進出場規則、滑價與交易成本紀錄.

### 第三階段: 量化交易與數據科學 (Day 16 – Day 23)
`目標`: 利用程式設計與統計數據進行策略回測與執行.
- [ ] **Day 16 — Python 金融編程基礎**: 掌握 `Pandas` 時間序列重採樣與 `NumPy` 向量化報酬率計算.
- [ ] **Day 17 — 金融數據獲取 (API Integration)**: 整合行情 API, 處理復權價格 (Adjusted Close) 與 Survivorship Bias.
- [ ] **Day 18 — 策略回測 (Backtesting)**: 嚴格避免 Look-Ahead Bias (未來函數), 納入交易手續費、滑價與 Sharpe/Max Drawdown.
- [ ] **Day 19 — 自動化技術指標開發**: 以 Go/Python 實作自動化跨標的技術掃描器與訊號告警.
- [ ] **Day 20 — 均值回歸與趨勢跟隨策略**: 比較 `Mean Reversion` (配對/統計套利) 與 `Trend Following` 的尾部風險分佈.
- [ ] **Day 21 — 機器學習在交易中的應用**: 評估 `Random Forest` / 特徵工程在低信噪比金融序列的過擬合陷阱 (`Purged K-Fold`).
- [ ] **Day 22 — 高頻交易 (HFT) 與執行算法**: 實作與推導 `TWAP` / `VWAP` / `Implementation Shortfall` 拆單與滑價控制.
- [ ] **Day 23 — 量化風險模型 (`VaR` / `CVaR`)**: 實作歷史模擬法、變異數-共變異數法與 Monte Carlo `VaR` 壓力測試.

### 第四階段: 私募股權與基金管理 (Day 24 – Day 30)
`目標`: 了解大資金運作、新加坡基金架構與公司估值.
- [ ] **Day 24 — 私募股權 (`PE`) 概論**: `GP` 與 `LP` 權責、`2/20` 管理費與績效分潤 (`Carry` & `Hurdle Rate` / `Waterfall`).
- [ ] **Day 25 — 創業投資 (`VC`) 與初創融資**: 理解 `Seed` 至 `Series C` 估值、優先股清算權與稀釋計算 (`Cap Table`).
- [ ] **Day 26 — 新加坡可變動資本公司 (`VCC`)**: 掌握 `VCC` (Umbrella & Sub-funds) 資產隔離、稅務優惠與跨區遷冊機制.
- [ ] **Day 27 — 私募基金牌照 (`LFMC` vs. `RFMC` / MAS 框架)**: 了解持牌基金管理公司與註冊/豁免架構的資本與合規門檻演變.
- [ ] **Day 28 — 盡職調查 (Due Diligence) 實務**: 商業、財務與法律/技術 `DD` 檢核表與重大紅旗辨識.
- [ ] **Day 29 — 融資計畫書 (`Pitch Deck`) 與 `DCF` 估值**: 實作自由現金流折現模型 (`WACC`, `Terminal Value`) 與敏感度分析矩陣.
- [ ] **Day 30 — 畢業設計 (Capstone)**: 整合量化回測結果、風險控制 (`VaR`) 與基金設立架構 (`VCC`) 產出完整量化基金計畫書.

---

## 5. 新加坡 Banking / Wealth / Quant JD 目標矩陣 (取自 pkg/resume/jd)

| 分數 | 公司 | 職缺 | 對位重點 | JD 檔 |
| ---: | --- | --- | --- | --- |
| `82` | Balyasny | Macro Software Engineer | Go/Java + 關聯式 DB + AI Agent API; 補 FICC 與市場資料 | [查看](../../resume/jd/balyasny/macro_software_engineer.macro_technology.md) |
| `78` | GIC | AVP/VP, Solution Architect | 主權基金系統架構與平台治理 | [查看](../../resume/jd/gic/solution_architect.technology_group.md) |
| `78` | Citadel | Software Engineer | 投資組合/交易核心平台工程 | [查看](../../resume/jd/citadel/software_engineer.engineering.md) |
| `76` | Standard Chartered | Senior SWE Distributed Systems | 銀行核心分散式系統與高可用交付 | [查看](../../resume/jd/standard_chartered/senior_software_engineer.distributed_systems.md) |
| `75` | Longbridge | Senior Backend Engineer (Golang) | Go 財富管理 / 券商交易與帳務後端 (極貼合 Go + 錢包履歷) | [查看](../../resume/jd/longbridge/senior_backend_engineer.wealth_management.md) |
| `75` | Citadel Securities | Reg Reporting Software Engineer | 金融監管申報資料管線 (可對位 Data SDLC) | [查看](../../resume/jd/citadel_securities/reg_reporting_software_engineer.regulatory_reporting_engineering.md) |
| `74` | DBS Bank | Senior Associate, Backend Developer | 新加坡本地最大銀行消費金融後端 | [查看](../../resume/jd/dbs/senior_associate_backend_developer.consumer_banking.md) |
| `74` | WorldQuant | Quantitative Developer | 量化研究與回測基礎設施開發 | [查看](../../resume/jd/worldquant/quantitative_developer.technology_division.md) |
| `74` | GIC | AVP/VP, Software Engineer (Java) | 機構投資平台 Java 後端系統 | [查看](../../resume/jd/gic/software_engineer.java.md) |
| `67` | Citibank | Equity Derivatives Senior Java Developer | 股票衍生品交易管理技術 (補衍生品/希臘字母語彙) | [查看](../../resume/jd/citibank/senior_java_developer.equity_derivatives.md) |
| `66` | MAS | Senior Software Engineer (MEPS+) | 新加坡央行即時總額清算系統 (RTGS) | [查看](../../resume/jd/monetary_authority_of_singapore/senior_software_engineer.meps.md) |

---

## 技能樹總覽 (Skill Tree Diagram)

```mermaid
flowchart TD
    subgraph S1["Phase 1 · SG Banking, Tax & CFA L1 Prep (0-6M)"]
        FIN_MAS["MAS, SFA/FAA, AML/KYC & Banking Ops"]
        FIN_TAX["Asset Rebalance, DBS G3B, SRS & CPF SA"]
        FIN_CFA1["CFA L1 Core & SMU Value Investing"]
    end

    subgraph S2["Phase 2 · Equities, Quant Tech & CFA L1 (6M-1Y)"]
        FIN_EQ["SGX/CDP, S-REITs, Financial Statements & DCF"]
        FIN_QUANT["Python Backtest, VWAP/TWAP & VaR/CVaR"]
        FIN_GO["GitHub Go Matching Engine / Backtest Framework"]
    end

    subgraph S3["Phase 3 · Microstructure, Funds & Career Pivot (1-2Y)"]
        FIN_MICRO["VPIN Order Flow Toxicity & Kernel Bypass/DPDK"]
        FIN_CALC["Ito's Lemma, Black-Scholes & CFA L2 Valuation"]
        FIN_VCC["PE/VC, Singapore VCC & LFMC Fund Structuring"]
    end

    subgraph S4["Target Outcomes (2Y+)"]
        FIN_GOAL["Quant / IB Tech Pivot + SGD Million-Dollar Asset Base"]
    end

    FIN_MAS --> FIN_EQ
    FIN_TAX --> FIN_EQ
    FIN_CFA1 --> FIN_EQ
    FIN_CFA1 --> FIN_QUANT
    FIN_EQ --> FIN_VCC
    FIN_QUANT --> FIN_MICRO
    FIN_GO --> FIN_MICRO
    FIN_CFA1 --> FIN_CALC
    FIN_QUANT --> FIN_CALC
    FIN_MICRO --> FIN_GOAL
    FIN_CALC --> FIN_GOAL
    FIN_VCC --> FIN_GOAL
```

---

## 6. 推薦延伸閱讀與對照 (Cross-References)

- 深度數理推導 (VPIN / Ito's Lemma / VaR / DCF)、新加坡金融法規地圖、Go vs Python 程式碼範本與面試題庫見 [guide.md](guide.md).
- 若目標專攻低延遲撮合與量化系統底層實戰見 [HFT & Trading Systems](../hft/README.md).
- 若目標專攻電子錢包帳本、多通道支付與清算對帳見 [Wallet & Payment Gateway](../payment/README.md).
- 若目標關注金融監理與政策控制自動化見 [Compliance / GRC](../compliance/README.md).
- 完整履歷事證見 [Resume.md](../../resume/Resume.md).
