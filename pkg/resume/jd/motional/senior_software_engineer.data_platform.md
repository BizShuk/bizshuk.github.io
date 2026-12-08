---
company: "Motional"
title: "Senior Software Engineer - Data Platform"
department: "Infrastructure"
role_type: ic
role_facing: internal
domain: data_ai
job_post_id: "8005081003"
url: "https://motional.com/open-positions/?gh_jid=8005081003#/8005081003"
source: greenhouse
posted: 2026-09-25
expiry: null
fetched: 2026-11-27
created: 2026-11-27
min_years: 3
education: bachelor_cs
score: 78
status: not_applied
status_updated: 2026-11-27
---
# Motional - Senior Software Engineer - Data Platform

[← 回到 Motional 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `78 / 100`
>
> `結論`: 標題是 Senior Software Engineer - Data Platform, 不是 Staff. 職級與履歷的 Senior 對得上, 不構成跨兩級. 硬性要求裡的分散式系統, 資工學歷, 持續交付都命中, AWS 只命中一部分. 領域缺口是資料工程: 履歷厚的是 wallet 資料架構與資料生命週期, 不是每月處理 petabyte 的管線工程師. `Python` 與 `SQL` 的扎實開發這條, 依 2026-12-06 規則, 未指定專門函式庫的 Python 要求算命中; 敘事仍只寫腳本與簡單測試, 不得寫成生產主力. 值得投, 面試要改口說資料平台, 不要說自己做過自動駕駛資料湖.
>
> `符合的部分`:
>
> - `BS or MS in Computer Science`: 中央大學資工碩士, 東華大學資工學士.
> - `distributed system design and development`: ByteDance wallet 的跨資料中心通道, 區域遷移與交易資料備援; Change Healthcare 的事件與微服務.
> - `fast-paced, continuous delivery`: TSMC 以 Argo CD 與 Terraform 做 GitOps; Droi 與 Change Healthcare 有 Jenkins 與 CI.
> - AWS 的一部分: Change Healthcare 的 Lambda 共用框架, S3 事件批次, CloudFront, CloudWatch. 認證是 2018/08 SAA.
> - 加分的基礎設施監控: TSMC 棧含 Prometheus, Grafana, EFK.
> - 加分的跨職能: ByteDance 跨團隊對齊新資料中心, Change Healthcare 帶 5 人並做過 30+ 輪面試.
> - 加分的 agentic workflow 只有個人規模: 2026/06 起的 Agent SDK 與語音 agent 原型.
> - `Strong development experience with Python and SQL`: SQL 在履歷 Language 欄. 依 2026-12-06 評分規則, 未指定專門函式庫或高效能用法的 Python 開發要求算命中. 敘事只寫腳本與簡單測試, 不得寫成 Python 生產主力.
> - 新加坡 PR, 職缺地點在 Singapore.
>
> `不符合的部分`:
>
> - `3+ years` 作為 data engineer 或 data pipeline engineer: 沒有這個職稱的連續三年. Gamesofa 2012/11-2015/04 做過 analytics 與 data pipeline, 距今久. ByteDance 三年多是 wallet 資料架構, 不是 ETL 職稱.
> - `AWS` 的 `EKS` 與 `ETL` 沒有點名經驗. Kubernetes 出現在 TSMC 五個月與 Droi, 沒有寫 EKS. 沒有 petabyte ETL 的事實.
> - 每月 petabyte, vector datastore, data warehouse, data lineage 被全公司採用: 履歷沒有這些系統.
> - 自動駕駛或 robotaxi: 沒有. 這是加分不是硬性要求.
>
> `投遞前必問`:
>
> - 面試程式題是否綁 Python. 若綁死, 要事先決定是否仍投.
> - Data Processing, Data Discovery, Data Lineage 三條裡這個名額坐哪一條.
> - 新加坡編制的資料實際留在哪裡, 以及 on-call.
> - Senior 的層級是否還會往 Staff 篩, 標題與內文都是 Senior.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Motional |
| 職稱 (Title) | Senior Software Engineer - Data Platform |
| 部門 (Department) | Infrastructure |
| 角色類型 (Role Type) | `ic` · `internal` · `data_ai` |
| 地點 (Location) | Singapore, Central, Singapore |
| 職缺編號 (Job Post ID) | `8005081003` (requisition `MOTI-757`) |
| 原始連結 (Original Link) | <https://motional.com/open-positions/?gh_jid=8005081003#/8005081003> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `3 年以上` data engineer 或 data pipeline engineer |
| 學歷要求 (Min Qualification) | `bachelor_cs` (原文 BS or MS in Computer Science or related field) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

Data Platform 團隊把公司的大量資料變成 Machine Learning 與 Autonomy 工程師能用的結果. 原文寫每月把 petabyte 級原始資料轉成洞察, 並點名三條: Data Processing 管線, Data Discovery (metadata, vector datastore, data warehouse), 以及剛起步的 Data Lineage. 公司是 Hyundai Motor Group 與 Aptiv 的合資, 總部 Boston, 美國與亞洲有營運, 產品是自動駕駛. 部門 metadata 為 Infrastructure. `推論`: 這是內部資料平台, 使用者是自家 ML 與自動駕駛工程師, 不是外部客戶.

## 崗位職責 (Responsibilities)

- 參與設計與建造下一代資料基礎設施.
- 為 data discovery 與 data lineage 寫可擴充的後端服務.
- 寫高品質, 可維護的程式來處理 petabyte 級資料.
- 帶領高層系統設計, 並做高品質 code review 與技術貢獻.
- 用雲端 ETL 設計, 建造並維護可擴充的資料處理與存取.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `What We're Looking For`:

- `3+ years` 擔任 data engineer 或 data pipeline engineer 的專業經驗.
- 電腦科學或相關領域的 BS 或 MS.
- `Python` 與 `SQL` 的扎實開發經驗.
- 熟悉 AWS 服務與方案, 原文點名 `EKS`, `Lambda`, `ETL`.
- 分散式系統的設計與開發經驗.
- 能適應快節奏的持續交付環境.

`加分要求 (Preferred)` — 原文 `Bonus Points (not required)`:

- 基礎設施監控.
- 跨職能開發團隊.
- agentic workflow.
- 自動駕駛 (autonomous vehicles) 經驗.

`其他條件 (Other)`:

- 雇用類型 metadata 為 Full-time. 地點 Singapore.
- 標籤 `#LI-JL1`.
- 公司聲明為 EOE, 並參加美國 E-Verify. `推論`: E-Verify 是美國雇主義務的制式文字, 這個職缺地點在新加坡, 不代表必須在美國就業. 若流程要求美國工作權, 再停.
- Greenhouse 的 education 欄位是 `education_optional`, 與內文的學歷要求並存. 評分以內文的 BS 或 MS 為準.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | Senior IC. 標題與職責都是設計, 實作, code review, 沒有帶人編制 | `原文` 標題 Senior Software Engineer, 職責沒有 direct report |
| 影響範圍 (Scope) | 公司資料平台的一條主線, 使用者是內部 ML 與 Autonomy 工程師 | `原文` vital link, petabytes each month, ML and Autonomy engineers |
| 組織位置 | 內部平台, 服務會做模型的工程團隊, 不是車隊商業化本身 | `原文` Infrastructure 部門, 三條資料倡議 |
| 業務壓力 | 車隊與 ML 需求變大, discovery 要新建, lineage 剛開始 | `原文` rapidly scaling fleet, build out this new discovery platform, getting started with data lineage |
| 成長天花板 | 上一級應是 Staff 或資料平台 lead, JD 沒有寫出階梯 | `推論` 同一公司另有 Principal 職缺樣本, 不代表這條團隊一定有空位 |
| 風險與紅旗 | 三條倡議寫在同一則 JD, 實際名額可能只做其中一條. petabyte 與 AV 是領域門檻, 履歷對不上時容易在系統設計輪被比下去 | `原文` 三條都寫成 this role is a key contributor. `推論` 篩選會用 Python 與資料職稱 |

`角色本質`: 自動駕駛公司裡的資料平台 Senior, 把大量原始資料做成 ML 能用的發現與血緣, 職級不高, 領域很專.

## 機會 (Opportunities)

- `能力資產`: 做完會多出 petabyte 級資料平台, discovery 或 lineage 的生產證據, 以及 AWS ETL 的實名經驗. 這是履歷現在缺的資料工程尺度.
- `軌道轉換`: 從 wallet 資料架構走到 ML 資料平台, 還不是模型研究, 也不是客戶面向. 對之後的資料平台 Staff 有用.
- `市場訊號`: 庫內資料與 AI 基礎設施職缺已有 Airwallex Data and AI Lead 與 NUS AICET. 這一檔補的是自動駕駛資料平台, 樣本仍少. `推論` 不能外推成產業成長率.
- `槓桿與網絡`: Motional 的自動駕駛品牌對 ML 資料職缺有辨識度. 接觸的是內部 ML 與 Autonomy, 不是銷售.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 把 ByteDance 資料生命週期改寫成平台能力: 駐留, 保存, 跨中心一致, 被 wallet 以外的業務採用 | 1 週 | 一頁敘事, 每句能指回履歷, 不出現 petabyte 或數倉 |
| 確認 Python 是否為篩選語言 | 3 天 | 有書面或 recruiter 答覆 |
| 列出已用過的 AWS 服務清單, 與 EKS, Lambda, ETL 分開 | 3 天 | Lambda 與 S3 有專案, EKS 與 ETL 標成沒有 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備資料發現與血緣的系統設計, 用自己的跨中心遷移當失敗模式素材 | 面試前 | 能講一致性與回溯, 不假裝做過 catalog |
| 準備 SQL 與管線正確性的例子, 語言用履歷有的 Java 或 Go 起頭, 再說明 Python 不是主力 | 面試前 | 不被要求現場改口成 Python 專家 |
| 反問三條倡議的實際配置與新加坡資料邊界 | 每輪 | 知道自己會坐哪一條 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 畫出現有處理, 發現, 血緣的邊界與一個最痛的採用缺口 | discovery 新建, lineage 剛起步 |
| 60 天 | 交付一個 discovery 或 lineage 後端的可用切片, 含失敗與監控 | 管線要穩, 使用者是 ML 工程師 |
| 90 天 | 該切片有內部團隊採用, 並有延遲或失敗率可看 | 車隊規模變大時平台不能只靠專案 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: wallet 資料架構"] -->|"補上資料平台生產證據"| B["Motional Data Platform Senior"]
    B -->|"把 discovery 或 lineage 做成多團隊採用"| C["資料平台 Staff"]
    B -->|"轉去 ML 平台排程與特徵"| D["ML 基礎設施 IC"]
```

到達下一步所需的證據:

- 一條被 ML 或 Autonomy 團隊實際查詢的 discovery 或 lineage 服務, 有資料量與故障紀錄.
- 若要走向 ML 基礎設施, 還要補上模型部署或特徵管線, 履歷目前只有五個月的 GPU 推論排程.

## 我的對位敘事 (Positioning Angle)

順序: 學歷與 12 年分散式系統, 接著 ByteDance 把一次性遷移做成可重複使用的資料生命週期, 再承認這不是 petabyte ETL. Python 要在第一輪就講清楚, 主動給 SQL, Java, Go 的證據. 不要講自動駕駛, 也不要把個人 Agent SDK 放到主敘事, 它只對上加分的 agentic workflow.
