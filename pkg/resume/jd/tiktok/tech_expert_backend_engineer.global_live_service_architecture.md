---
company: "TikTok"
title: "Tech Expert/Backend Engineer - Global Live (Service Architecture)"
department: "Backend"
role_type: ic
role_facing: internal
domain: null
job_post_id: "7189152655650195769"
url: "https://lifeattiktok.com/search/7189152655650195769"
source: direct
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: bachelor_cs
score: 78
status: not_applied
status_updated: 2026-12-07
---
# TikTok - Tech Expert/Backend Engineer - Global Live (Service Architecture)

[← 回到 TikTok 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `78 / 100`
>
> `結論`: Global Live 服務架構的 Tech Expert / 後端. 硬性只有 CS 基礎與微服務, 履歷的共用框架與微服務治理對得上. 文字太簡略, 實際範圍要問.
>
> `符合的部分`:
>
> - 錢包與交易一致性: ByteDance 錢包資料層的對帳, 交易一致性與跨資料中心交易資料備援; 另有清算結算服務重試造成鎖競爭事故的排查.
> - 微服務: 微服務治理, gRPC 與 Kitex, 共用框架.
> - 跨機房: ByteDance 跨資料中心備援框架與 EU 資料遷移, 受限資源下擴容約 `50%`.
>
> `不符合的部分`:
>
> - JD 文字極簡, 實際職責與職級不明.
>
> `風險與紅旗`:
>
> - 前雇主回聘: 2026/08 才離開 ByteDance (TikTok PTE. LTD.) 的錢包資料層. 庫內既有 ByteDance 檔已註記這是投遞必問 (回聘資格, 能否回原 BU, 職級與薪資錨點); 庫內與記憶沒有明文的冷卻期規定, 要先問 HR 或前主管.
> - TikTok 職稱多半不標職級, 實際級別要問.
>
> `投遞前必問`:
>
> - 回聘資格, 冷卻期與職級薪資錨點.
> - 實際職級與所屬團隊.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | TikTok |
| 職稱 (Title) | Tech Expert/Backend Engineer - Global Live (Service Architecture) |
| 部門 (Department) | Backend |
| 角色類型 (Role Type) | `ic` · `internal` · `null` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | Tech Expert |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | `7189152655650195769` |
| 原始連結 (Original Link) | [官方頁](https://lifeattiktok.com/search/7189152655650195769) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未明示 |
| 學歷要求 (Min Qualification) | 資訊相關學士 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 未標 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

官方頁未另寫團隊介紹, 見職責原文.

## 崗位職責 (Responsibilities)

原文:

- Mission of Global Live Service Architecture team is Build Real-time Interactive Architecture, Safeguard Global LIVE. And our vision is Create Technical Leading Global LIVE Architecture. Join us, you can deal with huge tech challenges, such as strict compliance requirements and complex global datacenter environments, and make LIVE a more stable, better performance, resilience and efficiency platform.
- In-depth understanding LIVE scenes, constructing a stable and reliable core business architecture
- Building advanced compliance-ideal architecture, a global low-latency and high-consistency system
- Confronting challenges in global multi-datacenter environments and multiple market regions, establishing a leading research and development quality and efficiency system
- Participating in global collaboration and driving the implementation of technological innovations
- Build AI system to support LIVE business, explore AI Agent and build AI application

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Bachelor's degree or higher in a related field, solid understanding of computer science fundamentals, operating systems, and networks
- Proficient in at least one programming language, familiar with microservices and common software architecture patterns

`加分要求 (Preferred)` — 原文:

- Capable of systematic problem-solving, excellent in abstracting issues, and possessing good communication skills and responsibility

`其他條件 (Other)`:

- 2026-12-07 以 lifeattiktok.com 公開職缺 API 取回全文, 當日仍在列. `source` 寫 `direct`.

## 我的對位敘事 (Positioning Angle)

主軸走 `共用框架 + 跨機房備援 + 可觀測性 + 容量規劃`. Kubernetes 與 Terraform 只講部署使用, 不主張平台或叢集所有權.
