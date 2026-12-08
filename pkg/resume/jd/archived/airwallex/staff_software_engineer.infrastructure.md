---
company: "Airwallex"
title: "Staff Software Engineer, Infrastructure"
department: "Infrastructure & Productivity / Citizen Developers Infrastructure"
role_type: staff_ic
role_facing: internal
domain: cloud_platform
job_post_id: "MCF-2026-1527486"
url: "https://www.mycareersfuture.gov.sg/job/engineering/staff-software-engineer-infrastructure-airwallex-4ccd01f37193e5c7a0fff3a8d5b23b3b"
source: mycareersfuture
posted: 2026-11-12
expiry: 2026-12-12
fetched: 2026-11-27
created: 2026-11-27
min_years: 6
education: null
score: 78
status: closed
status_updated: 2026-12-08
---
# Airwallex - Staff Software Engineer, Infrastructure

[← 回到 Airwallex 職缺評分表](../../airwallex/index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `78 / 100`
>
> `結論`: 標題是 Staff Infrastructure, 正文是 Citizen Developers 的內部平台, 職級寫成 Senior/Staff. 年資, Java / Go, Kubernetes, Argo CD 與 Terraform 都對得上. 扣分點是開發者體驗平台這一個領域形狀: 履歷的平台是資料落地與共用框架, 不是給非產品工程師走的 paved path. `Temporal` 只是 huge plus, 不把分數打進結構性區間.
>
> `符合的部分`:
>
> - `6+ 年`建置並營運後端或平台: 12+ 年.
> - 至少一種強型別後端語言 (`Golang`, `Java`) , 以及 `Python` 或 `Bash`: Java 4.5 年, 履歷列有 Golang 與 Bash. Go 沒有單獨年資, 但條文是至少一種, Java 已滿足 strong hands-on.
> - `Kubernetes` 與 GitOps, 理想是 `Argo CD` 與 `Terraform`: TSMC 以 Argo CD 做 GitOps, Terraform 描述叢集. 技能表另有 Istio.
> - 跨團隊的內部平台: ByteDance 的 change-region 流程被 wallet 以外的業務線採用. Change Healthcare 做過 Lambda, EventBus, Secret Manager 共用框架.
> - 模糊問題拆解與跨團隊合約: 遷移期限與後續平台化.
> - 新加坡: 現為 PR, 職缺寫 based in Singapore.
>
> `不符合的部分`:
>
> - `developer experience` 作為平台主軸: 既有平台解決的是資料落地與共用函式庫, 沒有寫過給多個產品團隊每天使用的內部開發者平台.
> - 加分 `citizen developer` / low-code, 使用者是 operations, finance, analyst: 沒有這類非工程師自助平台.
> - 加分 `Temporal` 或 Cadence, Step Functions, Airflow, 或大規模 Redis / Cassandra / HBase: 有 Redis 與 event-driven, 沒有這些 workflow 引擎的生產所有權. Step Functions 未出現在履歷.
> - 標題 Staff 對上履歷的 Senior Software Engineer (Tech Lead). 這是一級之差, 不是 Principal 那種跨兩級. 正文自己也寫 Senior/Staff.
>
> `投遞前必問`:
>
> - 這次開的是 Staff 還是 Senior. 標題, 正文與 MCF 薪帶 SGD 18,000 - 28,000 / 月要以哪一個為 offer 錨.
> - `Temporal` 是到職就要獨立維運, 還是團隊內有人可交接.
> - Citizen developer 目前的使用者部門與租戶隔離要求.
> - 與同日的 Senior Infrastructure, Senior DevOps 是否同一 hiring manager. 三者正文不同, 不要當成同一份 JD 的複本一起投.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Airwallex (雇主原文 `AIRWALLEX (SINGAPORE) PTE. LTD.`) |
| 職稱 (Title) | Staff Software Engineer, Infrastructure |
| 部門 (Department) | Infrastructure & Productivity / Citizen Developers Infrastructure |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `cloud_platform` |
| 地點 (Location) | 新加坡 City House, 36 Robinson Road. 全職. 正文: based in Singapore. 職缺數 3 |
| 職缺編號 (Job Post ID) | `MCF-2026-1527486` |
| 原始連結 (Original Link) | [MCF](https://www.mycareersfuture.gov.sg/job/engineering/staff-software-engineer-infrastructure-airwallex-4ccd01f37193e5c7a0fff3a8d5b23b3b) |
| 薪酬 (Package) | SGD 18,000 - 28,000 / 月 |
| 最低年資 (Min Experience) | `6 年` |
| 學歷要求 (Min Qualification) | 正文未寫 |
| 投遞狀態 (Status) | `closed` (更新於 2026-12-08, 新加坡職缺已關閉) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

`原文`: Citizen Developers Infrastructure 在 Infrastructure & Productivity 裡, 做內部平台, 讓非產品工程組織安全地建立並執行 workflow 與自動化. 目標是這些 citizen developer 能快上線, 同時預設帶著安全, 合規與工程實務.

同一則開頭的公司介紹寫 Airwallex 服務超過 150,000 家企業, 員工人數 over 1,800, 估值寫成 US$6.2 billion. 這些是職缺頁原文, 不是另查的新聞.

正文把這個角色稱為 Senior/Staff Software Engineer. 平台分成兩層: 給人用的開發體驗與 guardrail, 以及底下的 workflow 基礎設施.

## 崗位職責 (Responsibilities)

- 設計, 建置, 演進 citizen-developer 平台與工具, 讓人不必深入基礎設施也能建立並營運自動化或應用.
- 為這些應用建立安全的 SDLC 與 guardrail, 讓合規與安全成為預設.
- 做自助的開發與營運工具, 降低對中央平台工程師的依賴.
- 設計, 建置, 維護以 `Temporal` 為基礎的 workflow 基礎設施, 處理 multi-tenancy, 高可用與成本.
- 參與 `Kubernetes` 與 GitOps 基礎 (`Argo CD`, Helm, `Terraform`), 讓部署可重複, 可稽核.
- Code review, 技術設計, workflow 服務的 on-call, 必要時領導 incident 並推動長期修復.
- 寫標準, 實務與 reference architecture, 讓上層團隊能自助.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` - 原文 `Qualifications` 中未標 plus 的條目:

- `6+ 年` Software / Platform Engineering, 在生產環境建置並營運後端或平台服務.
- 至少一種強型別後端語言的實作, 例如 `Golang`, `Java`, 並熟悉 `Python` 或 `Bash` 做工具.
- 設計並建置給多個團隊用的內部平台或 developer tooling, 且重視 developer experience.
- `Kubernetes` 與 GitOps, 理想工具是 `Argo CD` 與 `Terraform`.
- 能在多團隊環境把平台限制說成 API, 合約與 paved path.
- 能在模糊中拆解問題並收斂.

`加分要求 (Preferred)` - 原文 strong plus / huge plus:

- 給非產品工程使用者 (operations, finance, analyst) 或 low-code / citizen-developer 環境做平台. strong plus.
- `Temporal` 或類似 workflow (Cadence, Step Functions, Airflow), 或大規模有狀態負載 (Redis cluster, Cassandra, HBase). huge plus.

`其他條件 (Other)`:

- 全職, 新加坡. 職缺數 3. 正文未附 EEO 或招募防詐段落. 同公司其他 MCF 職缺有, 這一則抓到的正文沒有, 不補寫.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 對外標題 Staff, 對內句子是 Senior/Staff. 職責是設計與營運平台, 含 on-call, 不是 people manager | `原文` |
| 影響範圍 (Scope) | 內部多個非產品團隊的自動化平台, 加上共用的 workflow 基礎設施 | `原文` |
| 組織位置 | 內部生產力平台, 服務金流公司, 本身不是支付產品 | `原文` |
| 業務壓力 | 讓非平台工程師能交付, 同時不把安全與合規留到事後. Workflow 還要處理租戶, 可用性與成本 | `原文` |
| 成長天花板 | 同一組織裡可走向更大的內部平台 Staff, 或 Infrastructure 的 lead. 正文沒有寫出上一級 | `推論` |
| 風險與紅旗 | Senior 與 Staff 寫在同一則, 職缺數 3, 容易被降級 offer. `Temporal` 出現在職責, 卻放在 huge plus, 到職後仍可能變成主工作 | `原文` |

`角色本質`: 內部自動化平台的資深 IC, 一半是開發者路徑, 一半是 workflow 基礎設施, 不是雲底層的 Kubernetes 控制平面負責人.

## 機會 (Opportunities)

- `能力資產`: 多租戶 workflow 平台與給非工程師的 guardrail. 這兩項現在履歷都沒有.
- `軌道轉換`: 不開新軌道. 從資料平台走到內部開發者平台, 仍是 `cloud_platform`.
- `市場訊號`: 庫內已有開發者平台與雲平台職缺. Airwallex 同時掛 Staff 內部平台, Senior 雲基礎設施與 Senior DevOps, 代表基礎設施在分隊招人, 不是單一職缺複本.
- `槓桿與網絡`: 支付公司的內部平台會碰到合規預設值. 品牌與既有 Airwallex 申請的關係需要自己控管, 避免三個基礎設施職缺同時進同一池.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 履歷把"被別的業務線採用的遷移流程"與"共用框架"分成兩句, 不稱作 citizen developer | 3 天 | 用詞與 JD 的 plus 項分開 |
| 只投這一檔作為 Airwallex 基礎設施的主投, 另外兩檔先問是不是同一池 | 1 週 | 沒有同時送出三份 |
| 準備 Temporal 與 Step Functions 的差異對照, 標成未在生產使用 | 1 週 | 一頁對照, 沒有假經驗 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 用 GitOps 與跨業務線採用講平台, 接著主動說使用者仍是工程師 | 首輪 | 面試官能複述這個界限 |
| 準備 multi-tenant 隔離的設計題, 材料用資料中心邊界而不是編造 Temporal | 面試前 | 設計含權限, 配額與稽核 |
| 反問 Staff 與 Senior 的職級決定者, 以及 on-call 範圍 | 每輪 | 知道 offer 職級由誰定 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 一條 citizen workflow 的權限與部署路徑圖, 標出仍要中央團隊手工做的步驟 | 降低對中央工程師的依賴 |
| 60 天 | 一項預設 guardrail 進 paved path, 而不是文件 | 安全與合規成為預設 |
| 90 天 | 一個租戶的成本或可用性改進, 有前後數字 | multi-tenancy 與 cost |

`1-3 年`:

```mermaid
flowchart LR
    A["資料平台 Tech Lead"] -->|"補 DX 敘事後投"| B["Staff, Citizen Developers"]
    B -->|"平台被非工程團隊採用"| C["更大範圍的內部平台 Staff"]
    B -->|"轉去帶人"| D["Infrastructure EM"]
```

到達下一步所需的證據:

- 一個非工程團隊不經中央平台人力就上線的路徑, 以及它擋下的風險.
- 若要走 EM, 需要新的直屬管理證據. 這個 IC 職缺本身不提供用人權.

## 我的對位敘事 (Positioning Angle)

順序: Kubernetes / Argo CD / Terraform, 然後是被其他業務線採用的內部流程, 然後才是 Java 共用框架. 最後一句主動說: 使用者是工程團隊, 還沒有做過 finance 或 analyst 的自助平台, 也沒有生產環境的 Temporal.

不要把 Staff 講成已經同等. 承認職稱是 Senior Tech Lead, 用跨團隊採用而不是用頭銜對齊.
