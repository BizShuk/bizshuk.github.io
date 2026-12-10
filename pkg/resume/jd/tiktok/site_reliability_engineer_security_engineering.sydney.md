---
company: "TikTok"
title: "Site Reliability Engineer, Security Engineering"
department: "R&D"
role_type: ic
role_facing: internal
domain: security
job_post_id: "A07575"
url: "https://lifeattiktok.com/search/7216220366128400696"
source: direct
posted: null
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 3
education: bachelor_cs
score: 54
status: not_applied
status_updated: 2026-12-10
---
# TikTok - Site Reliability Engineer, Security Engineering

[← 回到 TikTok 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `54 / 100`
>
> `結論`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `Go`: Go 是近年主力語言 (ByteDance Kitex / gRPC 微服務).
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `災備與資料遷移`: 跨資料中心災備框架 (binlog, RPO ≤1 分鐘, RTO 5 分鐘), 約 25 天線上零停機用戶級資料遷移.
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
>
> `不符合的部分`:
>
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | TikTok |
| 職稱 (Title) | Site Reliability Engineer, Security Engineering |
| 部門 (Department) | R&D |
| 角色類型 (Role Type) | `ic` · `internal` · `security` |
| 分軌 (Track) | `security` |
| 職級 (Level) | Mid |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `A07575` |
| 原始連結 (Original Link) | [官方職缺頁](https://lifeattiktok.com/search/7216220366128400696) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 3+ 年 (原文) |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 未標示 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

原文未另分節描述團隊.

## 崗位職責 (Responsibilities)


`About the Team`:

- As part of the Security Engineering team, we are responsible for supporting the company's construction of security capabilities and platform services, combining other teams to create efficient and high-quality service docking capabilities, enhancing interactive experience, and lowering the user's barriers to understanding and using security services.
- 1. Design and implement the security maintenance framework for the company's security infrastructure, and build cutting-edge SRE technologies for system deployment, upgrade, capacity planning and rapid troubleshooting and disaster recovery.
- 2. Design and develop the SRE infrastructure and maintenance tools for the full lifecycle of security system development; support the rapid iteration and system reliability for the company's security services.
- 3. Improve the automation and the intelligence of the SRE infrastructure and evolve it into a platform, and improve the overall reliability and efficiency of the company's security systems.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- 1. Bachelor's degree in Computer Science or related fields, with minimum 3 years of relevant experience.
- 2. Solid programming skills, mastering at least one of the programming skills such as Go/Java/Python, and being able to deliver high quality code.
- 3. Familiar with at least one of the web frameworks, such as Gin/Django/Spring, with a decent understanding of their design principles.
- 4. Deep understanding of Linux OS, sound knowledge of TCP/IP, HTTP, with good exposure to network, storage, as well as computer architecture.
- 5. Familiar with cloud native framework with experience in Kubernetes. Good experience with SRE tools such as Ansible, Argo CD, Promethues, and Grafana.
- 6. Passionate about self-studying cutting edge technologies and staying relevant. Strong communication and collaboration skills, and willing to take ownership.

`加分要求 (Preferred)` — 原文加分區:

- 1. Track record in developing large-scale SRE platform/tooling.
- 2. Experience in building and operating large-scale distributed systems with automation.

`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia.
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 轉資安軌道; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `Go + 分散式系統與高流量 + 可靠度與事故處理`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
