---
company: "Amazon"
title: "System Development Engineer, ICON"
department: "Systems, Quality, & Security Engineering / team-middle-mile-tech"
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "10617242"
url: "https://www.amazon.jobs/en/jobs/10617242/system-development-engineer-icon"
source: direct
posted: 2026-11-30
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: bachelor_cs
score: 62
status: not_applied
status_updated: 2026-12-10
---
# Amazon - System Development Engineer, ICON

[← 回到 Amazon 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `62 / 100`
>
> `結論`: Amazon SRE 工具鏈 SysDE (值班, 流量管理, 自動化), 對上 on-call 與自動化; 但要求網路, 儲存與作業系統的系統工程底子, 履歷偏應用層與資料層. 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `災備與資料遷移`: 跨資料中心災備框架 (binlog, RPO ≤1 分鐘, RTO 5 分鐘), 約 25 天線上零停機用戶級資料遷移.
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
>
> `不符合的部分`:
>
> - `網路工程 (BGP, 光網路, 交換)`: 履歷沒有網路設備, 路由協定或光傳輸經驗.
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
> - `C# / .NET`: 履歷沒有 C# / .NET, 依規則在非硬性限制時按 80% 覆蓋.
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
| 公司 (Company) | Amazon |
| 職稱 (Title) | System Development Engineer, ICON |
| 部門 (Department) | Systems, Quality, & Security Engineering / team-middle-mile-tech |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Mid |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `10617242` |
| 原始連結 (Original Link) | [官方職缺頁](https://www.amazon.jobs/en/jobs/10617242/system-development-engineer-icon) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-11-30 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Amazon has an opportunity for a System Development Engineer in our specialist Intelligent Cloud Hosting (ICON) team. This team hosts Amazon’s websites including Amazon’s global marketplaces and partner portals as well as consumer experiences such as Kindle, Alexa or Amazon Video. This team delivers the HTML that delights our customers and ensures that all underlying transactions are processed error-free. This includes payments, tax, contracts, returns, inventory, notifications; and brand new experiences that have never been done before. In short, we perform cloud infrastructure management at the biggest scale in the known universe. The ICON t...

## 崗位職責 (Responsibilities)

- Troubleshoot, debug, evaluate and resolve computer-identified alarms (Oncall), make feature enhancements, bug fixes, systems management, perform software deployments and migrations and host management during office hours.
- Develop tools and automations to achieve human free operations; modifying software in a way that leverages the overall system architecture.
- Create and updating a strategic SRE tool-kit built on AWS technology which is used across Amazon to deploy, monitor and operate the hundreds of thousands of services that power our highly distributed architecture. These tools include orchestration, predictive analytics, monitoring, problem diagnosis and automated repair.
- Analyse SRE (Site Reliability Engineering) data and deploy configurations that intelligently manage how traffic flows through our highly distributed architecture to our delighted customers.

`About the team`:

- The ICON team own connecting Amazon worldwide websites and other consumer experiences such as Kindle, Amazon Video, and Alexa to the internet. They ensure the highest level of availability, security and privacy of the web services that power the experience we deliver to our customers worldwide. This team centralize and optimize the infrastructure management from individual service teams and operate 120+ Tier-1 services. ICON own the routing layer built on top of AWS technology that connects traffic at low latency and protects the web services against malicious robot and DDoS attacks.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Experience in automating, deploying, and supporting infrastructure
- Experience programming with at least one modern language such as Python, Ruby, Golang, Java, C++, C#, Rust
- Experience in networking, storage systems, operating systems and hands-on systems engineering

`加分要求 (Preferred)` — 原文加分區:

- Experience with CI/CD pipelines build processes
- Knowledge of computer science fundamentals such as object-oriented design, operating systems, algorithms, data structures, and complexity analysis

`Acknowledgement of country`:

- In the spirit of reconciliation Amazon acknowledges the Traditional Custodians of country throughout Australia and their connections to land, sea and community. We pay our respect to their elders past and present and extend that respect to all Aboriginal and Torres Strait Islander peoples today.

`IDE statement`:

- Amazon is an equal opportunity employer and does not discriminate on the basis of protected veteran status, disability, or other legally protected status.
- Our inclusive culture empowers Amazonians to deliver the best results for our customers. If you have a disability and need a workplace accommodation or adjustment during the application and hiring process, including support for the interview or onboarding process, please visit https://amazon.jobs/content/en/how-we-hire/accommodations for more information. If the country/region you’re applying in isn’t listed, please contact your Recruiting Partner.

`null`:


`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia.
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 網路工程 (BGP, 光網路, 交換) | 領域 | 網路基礎課與實驗環境 | 6-12 個月 |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |
| C# / .NET | 技能 | 補 C# 專案 | 2-3 個月 |

`缺了會怎樣`: 可靠度 / 平台類職缺, 對上履歷的 99.99% SLO, on-call, 容量規劃與災備; Kubernetes 與 Terraform 只有部署層經驗, 不是平台擁有者. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 Kubernetes 平台擁有者經驗; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 可靠度與事故處理 + 災備與資料遷移`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
