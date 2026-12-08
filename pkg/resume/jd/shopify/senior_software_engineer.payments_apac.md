---
company: "Shopify"
title: "Senior Software Engineer - Payments (Singapore, APAC)"
department: "Payments / Ledger"
role_type: ic
role_facing: internal
domain: payments
job_post_id: "4489808063"
url: "https://www.linkedin.com/jobs/view/4489808063"
source: direct
posted: 2026-12-01
expiry: null
fetched: 2026-12-04
created: 2026-12-04
min_years: null
education: null
score: 82
status: not_applied
status_updated: 2026-12-04
---
# Shopify - Senior Software Engineer - Payments (Singapore, APAC)

[← 回到 Shopify 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-04, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `82 / 100`
>
> `結論`: APAC 的小型資深團隊, 做 Shopify Ledger, 讓 payments, payouts, refunds 與費用分帳在規模下可對帳, 可審計. 硬性沒寫死年資, 要求的是分散式系統, 一致性 / 冪等 / 故障恢復, 以及 `Ruby` 或 `Go` 其一. 履歷的 Go, 錢包對帳與 99.99% SLO 直接對上. 日常會在核心平台寫 `Ruby on Rails`, 新服務才用 Go. Rails 不是硬性 (加分項), 但會是第一週就要碰的棧, 這是主要缺口. 與同庫 [Standard Chartered Distributed Systems](../standard_chartered/senior_software_engineer.distributed_systems.md) (`76`) 相比, 這檔語言門檻明確接受 Go, 支付領域又是加分且履歷有錢包, 所以分數較高.
>
> `符合的部分`:
>
> - 後端與分散式系統, 服務設計, 生產維運: 微服務, 跨機房, on-call 與事故處理.
> - 高可靠, 可擴展系統, 且對一致性, 容錯, 冪等, 恢復或資料完整性有強保證: 錢包對帳, 交易一致性, 跨機房冗餘, 99.99% SLO.
> - 後端語言精通 `Ruby` 或 `Go`: 履歷有 Golang, ByteDance 用 Go 微服務.
> - 加分: 支付 / 金融系統; 資金移動, ledger 或會計原語的相鄰經驗 (對帳, 交易一致性, 而非獨立 ledger 產品); on-call; 使用 AI 工具加速開發 (2026/06 起).
> - 英文寫作與跨時區非同步協作: TOEIC 830, Change Healthcare 為美國遠端團隊.
> - 新加坡 PR, 職缺在新加坡 / APAC.
>
> `不符合的部分`:
>
> - 職責寫明要在 Shopify 核心平台寫 `Ruby on Rails`, 新服務才用 Go. Rails 是加分項, 履歷沒有 Ruby. 硬性已用 Go 滿足, 但入職後的核心代碼庫仍是缺口.
> - 加分項的跨境商務 (關稅, 稅務, FX, 合規) 沒有做過, 不杜撰.
> - Ledger 作為產品 (charges, payouts, refunds, fee splits 的可審計真實來源) 履歷沒有同名系統, 只有錢包資料層與對帳, 規模說法要收斂, 不要把 5M QPS 直接說成 Shopify 的 ledger 流量.
>
> `投遞前必問`:
>
> - 團隊裡 Rails 與 Go 的實際比例, 以及不會 Rails 能否先從 Go 服務做起.
> - on-call 輪值與和北美重疊的會議頻率.
> - 薪帶未公開, 投遞前要問範圍.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Shopify |
| 職稱 (Title) | Senior Software Engineer - Payments (Singapore, APAC) |
| 部門 (Department) | Payments / Ledger |
| 角色類型 (Role Type) | `ic` · `internal` · `payments` |
| 地點 (Location) | 新加坡, APAC 團隊, 需與北美非同步協作 |
| 職缺編號 (Job Post ID) | `4489808063` |
| 原始連結 (Original Link) | [LinkedIn](https://www.linkedin.com/jobs/view/4489808063) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未載明年數, 要求後端與分散式系統深度 |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-04) |
| 抓取日期 (Fetched) | 2026-12-04 |
| 建立日期 (Created) | 2026-12-04 |

## 團隊背景 (Team Context)

幾乎每一筆經 Shopify 移動的錢 (付款, 撥款, 退款, 費用, 跨境銷售) 最後都要被正確記錄, 對帳並被信任. 這個小而資深的 APAC 團隊做 Shopify Ledger 基礎設施, 記錄並對帳 charges, payouts, refunds 與 fee splits, 作為餘額與交易歷史的可審計真實來源. 團隊位於支付, 跨境商務, 財務與資料的交界, 與北美的夥伴密切合作. 原文寫公司約 8,300 人.

## 崗位職責 (Responsibilities)

- 設計, 建置並維運高可靠, 可擴展的分散式系統, 處理 Shopify 的資金移動.
- 建置並維護讓資金移動準確, 可對帳, 可被信任的財務基礎設施.
- 在 Shopify 核心平台使用 `Ruby on Rails`, 新服務使用 `Go`.
- 與支付, 商務, 財務及資料團隊密切合作.
- 與全球時區的外部夥伴與供應商協作.
- 從釐清做法到交出可上線的系統, 端到端擁有模糊而高影響的問題.
- 以商家為先, 參與定義該建什麼, 而不只是怎麼建.
- 參加事故回應的 on-call 輪值.
- 使用 AI 工具加速工程流程, 概念驗證, 並提高日常開發品質.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `Qualifications`:

- 強的後端工程經驗, 在分散式系統, 服務設計與生產維運上有深度.
- 有設計, 建置並維運高可靠, 可擴展系統的實績, 這些系統對一致性, 容錯, 冪等, 恢復或資料完整性有強保證.
- 能在模糊中推進, 把定義不清的問題成形, 並以高擁有權往前帶.
- 英文寫作能力好, 能跨時區非同步協作.
- 系統設計與解題能力強, 能在正確性, 複雜度, 效能與交付速度之間做取捨.
- 精通 `Ruby` 或 `Go` 這類後端語言 (Shopify 招的是工程基礎, 不是特定棧).
- 能與多個內部團隊及外部夥伴協作.
- 願意偶爾在常規工時之外開會, 以便與全球團隊重疊.

`加分要求 (Preferred)` — 原文 `Nice to have`:

- 支付, 金融科技或其他金融系統經驗.
- 熟悉資金移動系統, ledger 或會計原語.
- 接觸過跨境或國際商務的關稅, 稅務, FX 或合規.
- 有 `Ruby on Rails` 或 `Go` 的實作經驗.
- 有維運生產系統並參加 on-call 的經驗.

`其他條件 (Other)`:

- 職缺在新加坡 / APAC. 招募流程可能使用 AI 工具篩選, 產出由招募團隊審核. 面試預設會錄製, 可向 recruiter 拒絕, 原文寫不影響申請.

## 我的對位敘事 (Positioning Angle)

主軸走 `Go + 對帳與交易一致性 + 跨時區協作`, 不要把履歷說成 Rails 工程師. 開場用 ByteDance 錢包的對帳, 跨機房一致性與 SLO, 對上 Ledger 要的正確性與恢復. 再講 Change Healthcare 的美國遠端協作, 回應 APAC 與北美的非同步. Rails 缺口要主動講, 並問能不能先從 Go 服務做起. 加分裡的 ledger 原語用對帳與交易一致性來對位, 不把錢包資料層說成已建過 ledger 產品.
