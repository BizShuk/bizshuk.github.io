---
company: "Google"
title: "Software Engineer III, Google Payments, Growth"
department: "Google Payments, Consumer Payments Growth"
role_type: ic
role_facing: internal
domain: payments
job_post_id: "121021413388624582"
url: "https://www.google.com/about/careers/applications/jobs/results/121021413388624582-software-engineer-iii-google-payments-growth/"
source: direct
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 2
education: bachelor_cs
score: 74
status: not_applied
status_updated: 2026-12-07
---
# Google - Software Engineer III, Google Payments, Growth

[← 回到 Google 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `74 / 100`
>
> `結論`: Google Consumer Payments Growth 團隊的 SWE III, 在新加坡, 做即時事件串流, 獎勵結算, 優惠券保管與應用內通訊. 最低年資 `2` 年遠低於履歷, 後端分散式系統與冪等結算, 交易一致性都能直接對上錢包資料層與對帳經驗; 缺的是成長, 獎勵, 優惠券這類產品領域, 以及實驗平台. 最大風險是職級: SWE III 低於 Senior / Tech Lead, 同團隊另有 Staff (`78`) 與 Senior Growth & Communications (`76`) 可比.
>
> `符合的部分`:
>
> - `2 years` 軟體開發與 `2 years` 後端分散式系統, 微服務, API: 12+ 年, ByteDance 錢包資料層 Go / Kitex / gRPC, 全球約 `5M QPS`.
> - 職責的 `idempotent financial settlement workflows ... strict transactional consistency`: 錢包資料層的對帳與交易一致性, 跨資料中心交易資料備援.
> - Preferred 的 `event-driven, pub/sub`: Kafka / RocketMQ 最高 `100k QPS`, 自寫 EventBus 框架.
> - Preferred 的分散式關聯式資料庫, 交易隔離與冪等: MySQL / PostgreSQL 分片 (多以 user id), SQL 調優與索引設計.
> - `AI-assisted development tools`: 2026/06 起使用多家模型並自建 Agent SDK.
> - 新加坡 PR, 不需要簽證.
>
> `不符合的部分`:
>
> - 最低資格的領域項 (`consumer payments, loyalty or reward platforms, promotional voucher systems, or growth funnel optimization`): 履歷是錢包資料層與對帳, 沒有獎勵, 優惠券或成長漏斗產品經驗, 只能說相鄰.
> - `A/B testing, counterfactual logging, causal attribution` 與特徵儲存: Gamesofa 時期 (2012-2015) 有 A/B testing 與資料管線, 規模與年代都不同, 不可主張現代實驗平台.
> - Spanner 與串流運算管線 (stream processing): 履歷沒有; Kafka 是訊息傳遞, 不等於串流運算.
> - 職責寫 `Java/C++`: Java 有生產經驗; C++ 履歷只有 LeetCode 與 Google 課程, 依規則只給 `80%`, 不可主張.
> - 職級: 職稱與最低年資 (`2` 年) 對應低於 Senior 的職級 (官方頁級別桶只顯示 `Mid`, Senior 職稱也顯示 Mid, 不能單看這個標籤), 履歷是 Senior / Tech Lead (12+ 年). 很可能被降級面試或定在較低職級, 薪酬錨點下降, 投遞前要先問清楚.
>
> `投遞前必問`:
>
> - 實際面試與定級是 SWE III 還是可談 Senior (L5).
> - 可否同時改投同團隊的 Senior / Staff 職缺.
> - 薪帶未公開, 投遞前要問範圍.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Google |
| 職稱 (Title) | Software Engineer III, Google Payments, Growth |
| 部門 (Department) | Google Payments, Consumer Payments Growth |
| 角色類型 (Role Type) | `ic` · `internal` · `payments` |
| 分軌 (Track) | `business` (消費者支付成長: 事件串流, 獎勵結算, 通訊) |
| 職級 (Level) | `Mid` (SWE III), 可能降級 |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | Google Careers `121021413388624582` |
| 原始連結 (Original Link) | [Google Careers](https://www.google.com/about/careers/applications/jobs/results/121021413388624582-software-engineer-iii-google-payments-growth/) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `2` 年軟體開發; `2` 年後端分散式系統 / 微服務 / API |
| 學歷要求 (Min Qualification) | Bachelor's degree (Computer Science 或相關領域) 或同等實務經驗 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

Consumer Payments Growth 團隊在新加坡, 負責 Google 全球消費者支付生態的使用者互動: 即時決策管線, 金融獎勵結算, 有狀態的任務 (quest) 引擎, 低延遲訊號聚合, 以及在支付介面上做成長機制. 與新加坡和美國的 PM, UX, Data Science, Risk / Security 協作.

## 崗位職責 (Responsibilities)

- 用 Java / C++ 設計並部署後端服務, 平台元件與 API, 支援即時事件串流與成長活動.
- 建置高效能通訊基礎設施, 在行動, 網頁與結帳介面送出個人化的應用內訊息與生命週期通知.
- 設計具冪等性, 嚴格交易一致性與防濫用控制的金融結算流程與數位優惠券保管系統.
- 設計低延遲特徵儲存與遙測管線, 配合 Data Science 做高速 A/B 測試, 反事實記錄與因果歸因.
- 運用 AI 輔助開發工具提升團隊開發速度, 測試覆蓋與可維護性.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `Minimum qualifications`:

- Bachelor's degree in Computer Science, or a related technical field, or equivalent practical experience.
- 2 years of experience with software development in one or more programming languages.
- 2 years of experience designing, building, and operating back-end distributed systems, microservices architectures, or APIs.
- Experience in consumer payments, loyalty/reward platforms, promotional voucher systems, or large-scale growth/conversion funnel optimization.

`加分要求 (Preferred)` — 原文 `Preferred qualifications`:

- Experience with event-motivated architectures, pub/sub messaging queues, and real-time stream processing pipelines.
- Experience with distributed relational databases (e.g., Spanner, SQL), schema lifecycle management, transaction isolation, and idempotency patterns.
- Familiarity with large-scale experimentation platforms, counterfactual evaluation, and collaborating with Data Scientists to measure incremental user behavior.
- Demonstrated interest and practical experience in utilizing modern AI-powered development tools to enhance software engineering workflows.

`其他條件 (Other)`:

- 官方頁: Google will be prioritizing applicants who have a current right to work in Singapore, and do not require Google's sponsorship of a visa. 新加坡 PR 符合.
- `source` 寫 `direct`, 2026-12-07 以官方 Google Careers 取得全文, 頁面仍可開啟並顯示完整職缺.

## 我的對位敘事 (Positioning Angle)

主軸走 `錢包資料層對帳, 冪等結算, 交易一致性 + 高流量後端 (全球 5M QPS)`, 對上職責裡最硬的一塊 (結算與一致性). 事件串流只講 Kafka / RocketMQ 與 EventBus, 不說串流運算. 成長與獎勵領域坦承沒有, 以支付資料的正確性當切入點. 這檔要先決定職級: 若只能拿 SWE III, 不如直接投同團隊的 Senior Growth & Communications 或 Staff Consumer Payments Growth.
