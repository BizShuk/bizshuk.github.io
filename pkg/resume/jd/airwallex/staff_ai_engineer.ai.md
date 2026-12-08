---
company: "Airwallex"
title: "Staff AI Engineer"
department: "Engineering / AI"
role_type: staff_ic
role_facing: internal
domain: data_ai
job_post_id: "260fdad2-74f5-4b94-b7af-caa7eec0393e"
url: "https://jobs.ashbyhq.com/airwallex/260fdad2-74f5-4b94-b7af-caa7eec0393e"
source: ashby
posted: 2025-05-21
expiry: null
fetched: 2026-11-27
created: 2026-11-27
min_years: 10
education: bachelor_cs
score: 74
status: not_applied
status_updated: 2026-11-27
---
# Airwallex - Staff AI Engineer

[← 回到 Airwallex 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `74 / 100`
>
> `結論`: Staff IC, 硬性清單比同團隊的 Lead AI 短. 10 年後端, 大規模分散式系統, JavaScript 與 CS 學位都達標, ByteDance 的資料架構可以對上 major impact. 拉出 80 的是一項硬性工具: `vector database` 履歷沒有. 生產 agent 的營運紀律主要寫在團隊介紹, 沒有全部升格成 Essentials. 同隊 Lead 的覆蓋率更低, 這一檔才是該隊的合理申請.
>
> `符合的部分`:
>
> - `10+ 年`後端: 12+ 年.
> - `major impact`: wallet 資料落地從專案變成平台屬性, 跨機房冗餘降低實作與維運, 原文寫 lowering implementation and maintenance effort by 2 job grades.
> - `Python`, `TypeScript` 或 `JavaScript`: 履歷有 JavaScript. 不靠 Python 達標.
> - 高併發, 高負載, 高可用的大規模分散式系統: 多資料中心的 wallet 資料與通道.
> - CS, Mathematics 或相鄰學位: M.S. CS.
> - 加分 `MLOps` 與 AI 產品的部署流水線: 只有部分. TSMC 5 個月的 GPU inference scheduler 是推論服務的排程, 不是完整的模型產品 MLOps. 加分項不把總分打到 80 以下的主因, 主因是 vector database.
>
> `不符合的部分`:
>
> - 硬性 `vector databases`: 沒有向量庫的建置, 查詢或營運紀錄. Elasticsearch 不是這條的替代聲明.
> - Staff 對 Senior Tech Lead 仍有一級差距. 影響半徑是一條資料平台, 不是 AI 應用的技術方向負責人.
> - 團隊介紹要求 agent 的 orchestration, evaluation, governance. 個人 Agent SDK 有多 provider 介面, 沒有企業生產的 eval 與權限邊界. 這些句子在團隊介紹, 不在 Essentials, 所以扣分停在舉證, 不另開結構性區間.
> - Ashby `workplaceType` 為 Hybrid 且 `isRemote` 為 true, 正文寫新加坡辦公室每週五天. 到勤制度未定, 不當成已符合或已不符合.
>
> `投遞前必問`:
>
> - Vector database 沒有作品時是否仍會進面試.
> - 五天進辦公室與 Ashby Hybrid / remote 哪個有效.
> - `publishedAt` 為 2025-05-21, 抓取時 `isListed` 仍為 true. 這個 Staff 缺是否還在招, 還是頁面未下.
> - 與 Lead AI Engineer 是否二選一. 覆蓋率較高的是本檔. 不要兩級一起投去換一個較低的職級錨.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Airwallex |
| 職稱 (Title) | Staff AI Engineer |
| 部門 (Department) | Engineering / AI |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `data_ai` |
| 地點 (Location) | SG - Singapore. 正文: 新加坡辦公室每週五天. Ashby `workplaceType` Hybrid, `isRemote` true |
| 職缺編號 (Job Post ID) | `260fdad2-74f5-4b94-b7af-caa7eec0393e` |
| 原始連結 (Original Link) | [Ashby](https://jobs.ashbyhq.com/airwallex/260fdad2-74f5-4b94-b7af-caa7eec0393e) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `10 年` 後端, 由正文抽出 |
| 學歷要求 (Min Qualification) | CS, Mathematics 或相鄰科系的學位, 未寫學士或碩士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

`原文`: Ashby 這批公司介紹與 MCF 那批不同. 這裡寫超過 675,000 家企業, 85+ licenses, 2,700 人以上, 27 個辦公室, 雙總部在 San Francisco 與 Singapore. 不把兩種人數合併成一個事實.

AI 團隊要做從金融軟體到 autonomous finance 的路徑. 產品名是 `Kai`, 連接 payments, accounts, transfers, cards, expenses. 工作範圍寫著 agent architecture, orchestration, context, knowledge, ontology, evaluation, governance, monitoring, reliability.

`原文`: 難點是模型機率性, 而移動資金要精度, 權限, 稽核, 確定性控制與監理. 工程師要定義哪一段用 AI 推理, 哪一段必須留在確定性的金融基礎設施.

## 崗位職責 (Responsibilities)

正文 `HOW YOU'LL MAKE IMPACT` 沒有條列, 整理如下, 不另加頁面沒有的職責:

- 為下一代 AI 方案定技術方向, 對象包含內部效率與客戶如何使用 Airwallex.
- 為 AI 應用設計並實作 API 與系統架構, 包含 agentic experience, 語言模型 workflow, search 與資料分析.
- 塑造 AI 應用 roadmap, 研究並應用新技術.
- 與跨職能團隊把產品目標做成可靠系統.
- 處理應用問題與缺陷, 維持客戶體驗的標準.

同頁 `YOU'LL THRIVE HERE IF` 是文化條件: 能接受尚未定局的品類, 接受模糊, 主動修問題, 直接溝通, 把複雜收成簡單. 不把它列成技術門檻.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` - 原文 `ESSENTIALS`:

- `10+ 年`後端軟體開發, 並對 AI 與語言技術有熱情.
- 交付過 major impact 的紀錄.
- 精通 `Python`, `TypeScript` 或 `JavaScript`.
- 設計並開發過高併發, 高負載, 高可用的大規模分散式系統.
- 使用過 `vector database`.
- CS, Mathematics 或相鄰科系的學位.

`加分要求 (Preferred)`:

- 熟悉 `MLOps` 實務, 以及 AI 產品的部署流水線.

`其他條件 (Other)`:

- 薪酬未公開. `expiry` 未載明.
- 正文要求新加坡辦公室每週五天. Ashby 另標 Hybrid 與 remote, 見投遞前必問.
- 招募防詐: 不在流程中索取銀行資料, 敏感證件或費用. 官方信箱 `@airwallex.com`. 不接受未經委託的獵頭履歷.
- Equal opportunity 聲明.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 標題 Staff, 職責含技術方向與架構, 沒有管理工程師. 與 Lead 那則的 people leadership 分開 | `原文` |
| 影響範圍 (Scope) | AI 應用的架構與 roadmap, 客戶與內部效率都寫到. 不是單一 API | `原文` |
| 組織位置 | 產品 AI, 坐在受監理的金融平台上. Kai 是客戶會碰到的介面 | `原文` |
| 業務壓力 | 把模型放進會動資金的產品, 同時保住確定性控制 | `原文` |
| 成長天花板 | 同隊上一級頁面是 Lead AI Engineer, 該檔另外要求帶人與生產 eval. 本檔沒有寫 Staff 之上的 IC 路徑 | `原文` 兩則 JD. `推論` IC 路徑未寫 |
| 風險與紅旗 | 刊登日起算已超過一年仍 listed. Hybrid 與五天到勤互相矛盾. Vector database 是短清單裡最像篩選器的一條 | `原文` |

`角色本質`: 金融產品上的 Staff AI 應用工程師, 要做 agent 與搜尋架構, 篩選條文卻主要還是資深後端加向量庫.

## 機會 (Opportunities)

- `能力資產`: 受監理環境裡的 AI 應用架構, 以及 vector retrieval 的生產用法. 後者是現在的硬缺口, 做成才補得上.
- `軌道轉換`: 不開新軌道. `data_ai` 已在庫內. 它把個人 SDK 推進到客戶資金場景.
- `市場訊號`: 同隊 Lead 與 Staff 並存, 且 Staff 頁面刊登很久. 雇主在分職級招 AI 應用, 不是只招研究員.
- `槓桿與網絡`: Kai 若成為對外產品, 這段經驗可對後續支付與 AI 職缺. 前提是頁面仍有效.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 問職缺是否仍開, 以及五天到勤是否為準 | 1 週 | 招募回覆, 否則不投 |
| 履歷不新增未使用的向量庫. 若要補, 只能是個人 SDK 上一個標明非生產的 retrieval 實驗, 並寫明沒有客戶資料 | 2 週 | 實驗頁有資料來源與非生產聲明 |
| 不同時投 Lead AI | 投遞當下 | 申請只有本檔 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 用 wallet 平台講 major impact 與高可用, 用 SDK 講多模型介面, 兩者不要併成一個生產 AI 系統 | 面試前 | 開場 3 分鐘內主動切開 |
| 準備一個搜尋或資料路徑的設計, 向量庫部分標成尚未在生產使用 | 面試前 | 設計含權限與稽核, 不只有相似度 |
| 反問 Kai 現在哪些動作是確定性 API, 哪些已交給模型 | 面試 | 得到邊界或"仍在定義" |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 一張 Kai 或內部助手的動作地圖, 標出必須留在確定性系統的步驟 | 資金動作不可只靠機率 |
| 60 天 | 一條有權限檢查的讀取型流程, 不直接執行付款 | 客戶體驗與控制並存 |
| 90 天 | 一個失敗可追溯的模型呼叫路徑, 含逾時與人工接手 | 可靠性 |

`1-3 年`:

```mermaid
flowchart LR
    A["後端 Tech Lead 加個人 SDK"] -->|"向量庫實驗標明非生產後投"| B["Staff AI Engineer"]
    B -->|"有生產 retrieval 與權限邊界"| C["同隊 Lead 或更大的 AI 平台"]
    B -->|"只做應用修補"| D["停留在 Staff 應用"]
```

到達下一步所需的證據:

- 一個接上企業資料的 retrieval 路徑, 有權限, 延遲與錯誤預算.
- 若要升 Lead, 還需要帶人證據. 本檔不做績效管理.

## 我的對位敘事 (Positioning Angle)

順序: 12 年後端與 wallet 資料平台的影響, 然後 JavaScript 與分散式系統, 然後個人多模型 SDK, 最後主動說沒有向量庫, 也沒有把 SDK 接到企業流量.

必須主動處理的弱點: vector database, 以及 Staff 職級. 不要把 Elasticsearch 或 Redis 說成向量庫. 不要同時申請 Lead 來增加面試機會.
