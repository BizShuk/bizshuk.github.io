---
company: "Airwallex"
title: "Senior Software Engineer, Machine Learning Platform"
department: "Engineering / Risk Platform"
role_type: ic
role_facing: internal
domain: ml_infra
job_post_id: "89fccb81-c8cc-4769-be0c-9ed078e1a03b"
url: "https://jobs.ashbyhq.com/airwallex/89fccb81-c8cc-4769-be0c-9ed078e1a03b"
source: ashby
posted: 2026-10-08
expiry: null
fetched: 2026-11-27
created: 2026-11-27
min_years: 5
education: bachelor_cs
score: 55
status: not_applied
status_updated: 2026-11-27
---
# Airwallex - Senior Software Engineer, Machine Learning Platform

[← 回到 Airwallex 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `55 / 100`
>
> `結論`: Risk Platform 的 ML 平台 IC. 5 年工程, 學位, Java 與 Kubernetes 對得上, 但硬性要求裡的 `3+ 年`必須集中在訓練基礎設施, 模型服務或 MLOps 平台. 履歷只有 TSMC 5 個月的 GPU inference scheduler. PyTorch 等訓練框架與 GPU 架構也沒有. 這是 ML 平台職涯的結構性缺口, 不是支付領域知識可以補的那種單一領域扣分.
>
> `符合的部分`:
>
> - `5+ 年`軟體工程: 12+ 年. 這只滿足前半句, 不滿足後面的 3 年 ML 平台.
> - 學士或碩士, CS, Engineering 或相鄰: M.S. CS.
> - `Python`, `Java` 或 `C++` 的扎實能力: Java 4.5 年達標. 不把 Python 或 C++ 算進這條.
> - 分散式編排, 例子含 `Kubernetes`, Ray, Kubeflow Pipelines, Airflow: Kubernetes 達標. 例子不是四個都要.
> - 加分雲平台: AWS, 含 Solutions Architect Associate. 沒有頁面上的大規模低延遲 ML 基礎設施.
> - 加分 LLM: 個人多模型 SDK 與 voice prototype. 不是模型加速框架, 也不是訓練優化.
>
> `不符合的部分`:
>
> - `至少 3+ 年`聚焦在 model training infrastructure, model serving 或 MLOps platform: TSMC 2022/03-2022/07 約 5 個月, 對象是 inference job scheduler, 不是 3 年的平台所有權. 2026/06 起的 AI 工作是個人應用, 不是訓練或 serving 平台.
> - `PyTorch`, `TensorFlow`, `JAX` 與 model training execution engine 的實作: 履歷沒有這些框架.
> - `GPU architecture`, hardware acceleration, 以及基於 GPU 的訓練或推論優化: scheduler 是把 n 個任務排上 m 個 GPU, 讓池子維持滿載. 這不是晶片架構或 kernel 級優化.
> - 加分 `NVIDIA Nsight Systems` 這類 profiling: 沒有.
> - Python 非主語言. 這一條被 Java 的 OR 接住, 所以不單獨成否決, 但團隊日常仍可能是 Python. 面試要主動講.
>
> `投遞前必問`:
>
> - `3+ 年` ML 平台是否為履歷篩選否決. 若是, 不投.
> - 工作內容偏訓練平台, 服務平台, 還是風險特徵流水線. 只有後者比較接近既有的資料平台經驗, 而正文寫的是前兩者.
> - 五天進辦公室是否可談. 正文寫五天, 且喜歡現場協作.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Airwallex |
| 職稱 (Title) | Senior Software Engineer, Machine Learning Platform |
| 部門 (Department) | Engineering / Risk Platform |
| 角色類型 (Role Type) | `ic` · `internal` · `ml_infra` |
| 地點 (Location) | SG - Singapore. Ashby `workplaceType` OnSite. 正文: 每週五天進辦公室 |
| 職缺編號 (Job Post ID) | `89fccb81-c8cc-4769-be0c-9ed078e1a03b` |
| 原始連結 (Original Link) | [Ashby](https://jobs.ashbyhq.com/airwallex/89fccb81-c8cc-4769-be0c-9ed078e1a03b) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `5 年`軟體工程, 其中 `3 年`在訓練基礎設施, 模型服務或 MLOps 平台. 由正文抽出 |
| 學歷要求 (Min Qualification) | 學士或碩士, CS, Engineering 或相鄰技術科系 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

`原文`: Ashby 公司介紹為 675,000+ 企業, 85+ licenses, 2,700+ 人. 團隊頁寫 Risk Platform 保護 150,000+ 企業, 年移動金額 over US$260 billion, 200+ 國家, 90+ 貨幣. 兩個數字同時出現在同一份 JD, 此處並陳, 不自行統一.

Risk Platform 做註冊, 支付與登入的即時決策. 頁面寫 streaming pipeline 每天數十億事件, graph database, 交易評分模型, 以及處理告警的 LLM agent. 並寫不需要 fintech 背景.

這個職缺本人要做的是風險決策所依賴的機器學習平台: 開發, 部署, 監控與改善模型的資料和模型基礎設施.

## 崗位職責 (Responsibilities)

- 建置並擴展驅動風險決策的 machine learning platform.
- 設計可靠的資料與模型基礎設施, 把機器學習 workflow 產品化.
- 提高實驗與決策的速度和品質.
- 與 machine learning engineer, data scientist, product manager, risk specialist 合作, 把詐欺與風險問題做成可依賴的系統.
- 文化條件另寫: 自己擁有 roadmap, 主動修問題, 接受模糊, 跨時區, 接受每週五天進辦公室.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` - 原文 `ESSENTIALS`:

- `5+ 年`軟體工程, 其中至少 `3+ 年`聚焦 model training infrastructure, model serving systems 或 MLOps platforms.
- 學士或碩士, Computer Science, Engineering 或相鄰技術科系.
- 現代深度學習框架的實作, 例如 `PyTorch`, `TensorFlow`, `JAX`, 以及 model training execution engine.
- `Python`, `Java` 或 `C++` 的扎實能力.
- 分散式編排與 workflow, 例如 `Kubernetes`, Ray, Kubeflow Pipelines, Airflow.
- 扎實理解 GPU, 含 GPU architecture, hardware acceleration, 以及基於 GPU 的訓練或推論優化.

`加分要求 (Preferred)`:

- 模型加速框架與 `LLM`.
- 用 `NVIDIA Nsight Systems` 等工具做訓練與推論的效能剖析.
- `AWS` 或 `GCP`, 以及大規模, 低延遲的生產機器學習基礎設施.

`其他條件 (Other)`:

- OnSite, 每週五天. 薪酬未公開, 到期日未載明.
- 招募防詐與 equal opportunity, 與同批 Ashby 職缺同一套結尾.
- 團隊頁寫不需要 fintech 背景. 這是放寬, 不是一條技能要求.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 3 年訓練, serving 或 MLOps 平台 | 規模 / 職級 | 5 個月 scheduler 不能改寫成 3 年. 不投這一檔來換年資 | 不可短期補 |
| PyTorch / TensorFlow / JAX 與訓練執行引擎 | 技能 | 若要進 ML 平台軌, 需一個有訓練作業的專案, 而不是再做一個聊天 SDK | 中期 |
| GPU 架構與硬體加速 | 技能 | 與排程層分開學. 排程滿載不是 kernel 優化 | 中期 |
| Python 作為日常主語言 | 技能 | Java 已滿足 OR, 但此團隊的框架棧通常隨 Python. 要用作品證明能讀寫, 而不是口頭 | 中期 |

`缺了會怎樣`: 履歷會被讀成做過推論佇列的後端, 而這一檔要的是能讓風險模型被訓練, 部署與監控的平台工程師. 5 個月與 3 年的差會在第一輪履歷篩選結束.

`怎麼補`: 最高槓桿的單一動作是不要為這一檔臨時學 PyTorch 名詞. 若 ML 平台是目標軌, 下一個可舉證作品應該是一條真正跑訓練或 serving 的路徑, 有 GPU 利用率以外的指標. 在那之前, 風險與支付職缺應走後端與資料落地, 不走這則.

`值不值得轉向`: 不值得為了 Risk Platform 的品牌, 把主軌從後端平台轉成訓練基礎設施. `ml_infra` 可以是之後的分支, 但這一檔的 3 年條款表示現在還不是入口. 入口若存在, 應是承認排程層經驗的推論服務職, 而不是訓練平台.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | Senior IC. 頁面寫自己擁有 roadmap, 沒有帶人條文 | `原文` |
| 影響範圍 (Scope) | 風險決策用的模型平台, 影響註冊, 支付與登入的模型如何被交付 | `原文` |
| 組織位置 | 保護資金的平台, 頁面用損失與誤擋兩邊的成本描述. 不是成長功能團隊 | `原文` |
| 業務壓力 | 詐欺變化快, 決策常常在毫秒, 模型要能被快速實驗又不能失控 | `原文` |
| 成長天花板 | 向上是這個平台的 Staff 或風險平台 lead. 頁面沒有寫出 | `推論` |
| 風險與紅旗 | 公司介紹的 675,000 企業與團隊頁的 150,000 企業同時存在, 規模敘事不一致. 硬性的 3 年 ML 平台會讓相鄰經驗在篩選前就被拿掉 | `原文` |

`角色本質`: 風險模型的訓練與服務平台工程師, 不是風險策略分析師, 也不是只做 GPU 佇列的人.

## 機會 (Opportunities)

- `能力資產`: 若有一天做滿, 會得到訓練或 serving 平台的年資, 這正是現在缺的 3 年. 以目前履歷直接就任的機率不在覆蓋率分數裡, 資產也不該提前計入.
- `軌道轉換`: 會從一般平台轉到 `ml_infra`. 庫內已有 ML 基礎設施職缺, 所以不是全新軌道, 但對這份履歷是新的專職深度.
- `市場訊號`: 支付公司把 ML 平台放在 Risk, 並同時要求 GPU 與 workflow. 代表風控模型平台與雲平台在分家招人.
- `槓桿與網絡`: 風險平台會碰到資料科學與詐欺對抗. 沒有 3 年平台證據時, 這個網絡進不去.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 不送出申請, 除非招募書面說 5 個月 inference scheduler 可計算進 3 年 | 1 週 | 沒有書面例外就不投 |
| 履歷保持 scheduler 的原始長度 2022/03-2022/07, 不改成 ML platform 多年 | 立即 | 日期與 Resume.md 一致 |
| 若要準備作品, 範圍定成一條訓練或 serving 作業, 不定成另一個聊天介面 | 之後的個人時間 | 作品有作業系統而非只有對話 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 只有在獲面試時才準備. 開場說明 scheduler 是 packing 與佇列, 不是 GPU 架構 | 面試前 | 能畫出 n 個任務與 m 個 GPU 的邊界 |
| 不回答未做過的 PyTorch 訓練迴圈細節 | 面試 | 明確說沒有框架經驗 |
| 反問平台與風險科學的介面, 以及 on-call 是否包含模型品質 | 面試 | 得到責任邊界 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 只在已入職的前提下, 畫出一個模型從訓練到評分的路徑與擁有者 | 實驗速度與責任 |
| 60 天 | 一個部署或監控的可靠度修補, 不碰未掌握的 kernel | 決策系統可依賴 |
| 90 天 | 一個縮短實驗等待的改動, 有前後時間 | time-to-decision |

`1-3 年`:

```mermaid
flowchart LR
    A["後端平台加 5 個月排程"] -->|"先累積真實訓練或 serving"| B["ML Platform Senior"]
    B -->|"滿 3 年平台所有權"| C["ML Infra Staff"]
    B -->|"工作落在風險規則配置"| D["離開平台軌"]
```

到達下一步所需的證據:

- 連續的模型服務或訓練平台所有權, 時間要能對上 3 年條款, 而不是多段各數月的 PoC.
- 一個深度學習框架上的作業系統, 有失敗與資源指標.

## 我的對位敘事 (Positioning Angle)

這一檔不建議主動投. 若被問到相近職缺, 順序是: Java 與 Kubernetes 的平台交付, 然後用四句話講完 GPU scheduler 的 packing 行為, 然後停止. 不要接 PyTorch, Nsight 或訓練架構.

必須主動處理的弱點: 5 個月對 3 年, 以及 Python 不是主語言. 主動說 Java 是用來滿足 OR 的語言, scheduler 沒有做硬體加速.
