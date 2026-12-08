---
company: "ByteDance"
title: "Senior Backend Engineer - AML Engine Orchestration"
department: "AML, recommendation and ads ranking"
role_type: ic
role_facing: internal
domain: ml_infra
job_post_id: "MCF-2026-2118587"
url: "https://www.mycareersfuture.gov.sg/job/information-technology/senior-backend-engineer-aml-engine-orchestration-bytedance-a8557a807360627a7c0782f90090e656"
source: mycareersfuture
posted: 2026-11-26
expiry: 2026-12-10
fetched: 2026-11-27
created: 2026-11-27
min_years: 3
education: bachelor_cs
score: 74
status: not_applied
status_updated: 2026-11-27
---
# ByteDance - Senior Backend Engineer, AML Engine Orchestration

[← 回到 ByteDance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `74 / 100`
>
> `結論`: 這裡的 AML 是推薦, 廣告排序與搜尋排序的機器學習平台, 不是 anti-money laundering. 硬性六條裡, 學士, `Golang` 或 Python, 大規模分散式與多租戶, 分析與溝通, 以及 `3 年`都有對應. 領域缺口在職責本體: Kubernetes / Godel 上的訓練編排, 超大 embedding 的 GPU 訓練, 以及線上推論架構. 履歷相鄰的是 TSMC 5 個月的 GPU inference scheduler, 與 ByteDance 的多機房資料, 不是推薦模型訓練. Preferred 的 `VeRL`, `vLLM`, `Ray`, `TFX`, Yarn, Flink, Spark 都沒有. 值得投, 用排程與多機房對位, 不要把個人 agent 說成訓練系統.
>
> `符合的部分`:
>
> - CS 或相關學士以上: M.S. CS.
> - `Golang` 或 `Python` 至少一種: Golang 在履歷上. Python 不是主力, 見不符合的風險句.
> - 大規模分散式與多租戶的架構, 可靠性與擴展: ByteDance 跨機房資料平台, Kubernetes 上的多服務, Droi 的 BaaS.
> - 分析, 解決問題, 溝通, 工程實踐與文件: Tech Lead 的路線圖, 遷移框架與跨團隊採用.
> - `At least 3 years of relevant experience`: 12+ 年, MCF 也是 3.
> - Preferred 的 `Kubernetes`: TSMC 與 Droi 有. Yarn, Flink, Spark 沒有.
> - 職責裡的多機房, 多區域, 多雲排程適應: 做過跨資料中心通道與 EU 遷移. 那是資料移動, 不是 GPU 搶佔, 只能部分對上.
> - 新加坡工作權: 原文優先考慮已有工作權, 不需 ByteDance 擔保簽證. 履歷是新加坡 PR.
>
> `不符合的部分`:
>
> - 訓練 runtime, 超大 embedding, 大規模 GPU 訓練: 沒有. TSMC 是推論任務的 GPU 排程, 不是訓練.
> - 推薦與廣告模型的 API, 含 reinforcement learning, fine-tuning, distillation: 沒有.
> - 線上學習情境的分散式推論架構, 以及推薦 MLOps: 推論排程只在 TSMC 五個月, 沒有推薦系統.
> - Preferred: `VeRL`, `vLLM`, `Ray`, `TFX` 沒有. `vLLM` 與 GPU 排程只是同層相鄰, 不能寫成用過.
> - Preferred: Yarn, Flink, Spark 沒有.
> - 若實作語言以 Python 為主, 履歷會弱. 硬性允許 Golang, 所以這不是條文落空.
> - 2026/08 才離開 ByteDance wallet. 回聘不是加分, 是必問.
>
> `投遞前必問`:
>
> - 回聘與冷卻期. JD 沒寫政策.
> - 這 5 個職缺的日常是 Go 編排還是 Python 訓練 runtime.
> - Godel 是內部排程器的名字. 確認新加坡團隊改的是排程, 訓練 runtime, 還是線上推論, 三條職責不要假設都做.
> - 與 wallet 組織是否有利益或資料隔離, 前團隊知識能不能講.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | ByteDance Pte. Ltd. |
| 職稱 (Title) | Senior Backend Engineer - AML Engine Orchestration |
| 部門 (Department) | AML (recommendation, ads ranking, search ranking) |
| 角色類型 (Role Type) | `ic` · `internal` · `ml_infra` |
| 地點 (Location) | 新加坡 1 Raffles Quay, Singapore 048583. 全職. 職缺數 5 |
| 職缺編號 (Job Post ID) | `MCF-2026-2118587` |
| 原始連結 (Original Link) | [MyCareersFuture](https://www.mycareersfuture.gov.sg/job/information-technology/senior-backend-engineer-aml-engine-orchestration-bytedance-a8557a807360627a7c0782f90090e656) |
| 薪酬 (Package) | `SGD 11250-22500 / 月` |
| 最低年資 (Min Experience) | MCF `3 年`. 原文亦寫 at least 3 years of relevant experience |
| 學歷要求 (Min Qualification) | CS, Engineering 或相關學士以上 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

AML 團隊的任務是推進下一代機器學習演算法與平台, 用於公司的推薦系統, 廣告排序與搜尋排序, 並對核心業務產生影響. 這不是洗錢防治.

職責分成三塊: Kubernetes / Godel 上的分散式編排與資源效率; 下一代超大, 超深推薦模型的訓練系統; 下一代推薦系統的線上編排. 原文另寫優先考慮目前已有新加坡工作權, 且不需要公司擔保簽證的申請人.

公司使命與多元化段落是通用文案, 不當作團隊事實. 職缺亮點含一億以上使用者, 那是公司產品規模.

## 崗位職責 (Responsibilities)

`分散式編排與排程的資源效率`:

- 在 `Kubernetes` / `Godel` 生態擴充分散式編排框架. 按業務情境選框架, 並依情境優化叢集使用率與負載均衡.
- 為不同模型與任務整合並擴充 AutoScaling 與自動平行化. 用負載模型與分析方法自動調整資源請求, 追求大規模的使用效率與全域較優.
- 負責不同優先級服務的搶佔與再排程, 管理跨叢集與跨資源類型的自動複用. 處理多機房, 多區域, 多雲的排程與負載適應.

`下一代超大推薦模型的訓練系統`:

- 開發有彈性且穩健的分散式訓練 runtime, 聚焦超大規模 embedding 與大規模 GPU 訓練.
- 為未來的推薦與廣告模型 (例如 reinforcement learning, fine-tuning, distillation) 設計並優化分散式計算 API 與 runtime.
- 與平台團隊一起提高分散式訓練系統的可診斷性與可用性.

`下一代推薦系統的線上編排`:

- 為含超大 embedding 的線上學習, 建立穩健的分散式模型推論架構.
- 優化線上推薦與廣告模型架構的可用性, 以及 MLOps 流程.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `Minimum Qualifications`:

- CS, Engineering 或相關學士以上.
- 至少一種現代語言的紮實程式經驗, 例如 `Golang`, `Python`.
- 參與過大規模分散式系統與多租戶系統, 含架構, 可靠性與擴展.
- 分析與解決問題的能力.
- 溝通, 自驅, 工程實踐與文件.
- 至少 `3 年`相關經驗.

`加分要求 (Preferred)` — 原文 `Preferred Qualifications`:

- 熟悉大規模分散式排程系統, 如 `Kubernetes`, Yarn, Flink 或 Spark.
- 熟悉開源編排框架, 如 `VeRL`, `vLLM`, `Ray` 或 `TFX`.

`其他條件 (Other)`:

- 優先考慮已有新加坡工作權, 不需要 ByteDance 簽證擔保的申請人.
- MCF 全職, 職級 `Professional`, 職缺數 5.
- 原文有一處優先級的拼字錯誤, 語意仍是不同優先級服務的搶佔與再排程.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | Senior 後端 IC. 三塊職責跨排程, 訓練與線上推論, 可能不是一個人全做 | `原文`: 三塊並列; `推論`: 職缺數 5, 可能依塊分工, 需問 |
| 影響範圍 (Scope) | 推薦, 廣告與搜尋的平台層, 影響核心業務的資源效率與模型上線 | `原文` |
| 組織位置 | 內部 ML 平台, 服務排序業務. 是成本與成長的槓桿, 不是對外產品經理 | `原文` |
| 業務壓力 | 資源效率, 超大模型訓練, 以及線上推論的穩定. JD 沒寫為何這週開 5 個缺 | `原文` 的三塊; 開缺動機未知 |
| 成長天花板 | 平台 IC 往更資深的編排或訓練 runtime. 沒寫管理路徑 | `推論` |
| 風險與紅旗 | 回聘. 三塊職責過寬, 可能實際只做其中一塊卻用全套篩選. Python 訓練棧與 Go 編排棧沒說哪塊是新加坡的 | `原文`; `推論`: 篩選語言未知 |

`角色本質`: 推薦系統的編排與訓練平台 IC, AML 是模型平台縮寫, 入場靠分散式系統, 差別在 GPU 訓練與搶佔排程.

## 機會 (Opportunities)

- `能力資產`: 若做成, 會有 Kubernetes 上的 GPU 資源編排或訓練 runtime 的生產數字, 比 TSMC 五個月的推論排程更接近 ml infra 主線.
- `軌道轉換`: 從資料駐留轉到推薦基礎設施. 不是新的客戶軌. 庫內 TSMC AI HPC (`56`) 是管理與 HPC 缺口, 這檔是 IC 且硬性更貼.
- `市場訊號`: 職缺數 5, 只說明這次招多人, 不推論整個市場在擴張.
- `槓桿與網絡`: 前雇主內部語境. 必須先過回聘, 不能把舊同事網絡寫成確定優勢.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 確認回聘規則與這 5 個缺的語言, 以及三塊職責的實際分配 | 第 1 週 | 沒有回聘阻礙, 且語言含 Go, 才送 |
| 履歷把 TSMC 專案維持為 GPU inference scheduler, 並加一句與訓練 runtime 的差別 | 第 1 週 | 用詞不含 VeRL, vLLM, Ray, Spark |
| 準備多機房排程的可轉移點: 資料通道做過, GPU 搶佔沒做過 | 第 2 週 | 兩欄對照 |
| 2026-12-10 前送出 | 第 2 週 | MCF 有申請紀錄 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備 Kubernetes 排程故事: 佇列, 佔用, 完成後立即補下一個任務. 材料只用 TSMC 推論排程 | 第 3 週 | 10 分鐘, 結尾說明不是訓練 |
| 準備多區域容量故事: EU 遷移與通道收斂, 對上多機房負載, 不講成 GPU cluster | 第 3 週 | STAR 一段 |
| 若被問 embedding 或蒸餾, 直接說沒有, 把問題拉回資源請求與隔離 | 第 4 週 | 不臨時編模型結構 |
| 反問 Godel 的邊界, on-call, 以及新加坡代碼擁有哪一塊 | 第 4 週 | 5 題清單 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 讀懂負責那一塊的排程或 runtime 路徑, 修一個資源或可診斷性缺陷 | 使用效率或可診斷性 |
| 60 天 | 交付一個 AutoScaling 或負載相關的小改進, 有使用率前後數字 | 資源效率 |
| 90 天 | 寫下該塊的失敗模式與一個跨團隊的診斷改進 | 穩定與可用性 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: 資料平台 Tech Lead"] -->|"回聘通過後投遞"| B["AML 編排 Senior"]
    B -->|"累積 GPU 排程與使用率數字"| C["ML 平台更資深 IC"]
    B -->|"若實際做的是訓練 runtime"| D["訓練系統 IC"]
```

到達下一步所需的證據:

- 一個上線的排程或資源策略, 有叢集使用率或成本數字.
- 能說清自己沒碰的那一塊, 避免三年後履歷把三條職責都寫成個人成果.
- 若分到訓練 runtime: 需要有 embedding 或 GPU 訓練的具體變更, 否則仍只能寫編排.

## 我的對位敘事 (Positioning Angle)

順序是 `先解開 AML 縮寫, 再講分散式, 再把 GPU 停在推論排程`:

- 第一句說明自己理解這是推薦與廣告的 ML 平台, 並且人已經在新加坡, 不需要簽證擔保.
- 第二句用 Kubernetes 與大規模多租戶, 加上跨機房, 對上編排與多區域. 承認沒有 Godel, Yarn, Flink, Spark.
- 第三句用 TSMC 的推論佇列排程對上資源佔用, 明確排除訓練, embedding 與 vLLM.
- 必須主動處理的弱點: 回聘, 以及 Python 不是主力. 個人 Agent SDK 不要出現在這份敘事的主線, 它不證明訓練編排.
