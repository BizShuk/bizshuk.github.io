---
company: "Airwallex"
title: "Staff Software Engineer, AI Tooling, Information Security"
department: "Engineering"
role_type: staff_ic
role_facing: internal
domain: security
job_post_id: "86aab812-c169-4ddc-9193-828ed4441deb"
url: "https://jobs.ashbyhq.com/airwallex/86aab812-c169-4ddc-9193-828ed4441deb"
source: ashby
posted: 2026-10-19
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 7
education: bachelor_cs
score: 44
status: not_applied
status_updated: 2026-12-10
---
# Airwallex - Staff Software Engineer, AI Tooling, Information Security

[← 回到 Airwallex 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `44 / 100`
>
> `結論`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 結構性缺口大, 見缺口分析, 不建議投.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
> - `部署工具鏈 (deploy-only)`: Docker, Kubernetes (Istio), Terraform, Argo CD GitOps 用於部署與 CI/CD, 不是平台擁有者.
>
> `不符合的部分`:
>
> - `資料工程平台 (Spark, Airflow, dbt, 資料倉儲)`: 履歷資料工作偏 OLTP 資料層與離線回補協作, 沒有 Spark / Airflow / dbt 資料平台實作.
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `You'll work from our Sydney or Melbourne office three days a week.`
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Airwallex |
| 職稱 (Title) | Staff Software Engineer, AI Tooling, Information Security |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `security` |
| 分軌 (Track) | `security` |
| 職級 (Level) | Staff |
| 地點 (Location) | Melbourne / Sydney, Australia |
| 職缺編號 (Job Post ID) | `86aab812-c169-4ddc-9193-828ed4441deb` |
| 原始連結 (Original Link) | [Ashby](https://jobs.ashbyhq.com/airwallex/86aab812-c169-4ddc-9193-828ed4441deb) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 7+ 年 (原文) |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-10-19 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

原文未另分節描述團隊.

## 崗位職責 (Responsibilities)

- You’ll lead the development of AI tools and applications that improve how Airwallex protects its systems, data, and employees. You’ll build, monitor, and maintain the infrastructure behind internal tooling, including Kubernetes clusters, serverless workloads, ETL pipelines, and terabyte-scale log pipelines.
- Lead the development of AI tools and applications from inception through implementation.
- Build infrastructure that supports reliable internal tooling, including Kubernetes clusters, serverless workloads, ETL pipelines, and terabyte-scale log pipelines.
- Support incident response by developing tools for threat hunting, remediation, and security scanning.
- Partner with engineers and product engineering teams to identify automation opportunities and deliver security outcomes, including patching automation, gateways, and other services that reduce risk.
- Mentor Software Engineers and help raise the engineering bar across the team.
- You'll work from our Sydney or Melbourne office three days a week.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- A bachelor’s degree in Computer Science, Information Security, or a related field.
- At least 7 years of relevant software engineering experience.
- Experience working with production codebases.
- Experience with at least one scripting language, such as Python, and one systems programming language, such as Go or C/C++.
- Experience with modern cloud infrastructure, including data pipelines, serverless workloads, and Kubernetes.
- A track record of working autonomously and delivering high-quality projects on time.
- Strong communication and interpersonal skills, with the ability to work effectively with technical and non-technical stakeholders.
- The ability to investigate deeply and find the best solution to a problem.
- Obsessive curiosity, with a willingness to ask questions, gather context, and keep learning.
- InfoSec at Airwallex runs one of the most modern security teams in the world, protecting hundreds of thousands of customers and hundreds of billions of dollars. Our scale, funding, and industry make us a real target, so we skip the standard playbook of off-the-shelf tools and tiered SOC analysts and build almost everything ourselves, often with AI ahead of the rest of the industry. You'll go back to first principles constantly, because the off-the-shelf answer is rarely right for us, and we can build better than what already exists. If you want to build security from the ground up, against a real adversary, with people who are actually good at this, this is the team for you.

`Applicant Safety Policy: Fraud and Third-Party Recruiters`:

- To protect you from recruitment scams, please be aware that Airwallex will not ask for bank details, sensitive ID numbers (i.e. passport), or any form of payment during the application or interview process. All official communication will come from an @airwallex.com email address. Please apply only through careers.airwallex.com or our official LinkedIn page.
- Airwallex does not accept unsolicited resumes from search firms/recruiters. Airwallex will not pay any fees to search firms/recruiters if a candidate is submitted by a search firm/recruiter unless an agreement has been entered into with respect to specific open position(s). Search firms/recruiters submitting resumes to Airwallex on an unsolicited basis shall be deemed to accept this condition, regardless of any other provision to the contrary.

`加分要求 (Preferred)` — 原文加分區:

- Experience working in a high-growth technology company.
- Hands-on experience leveraging AI to build applications.
- Experience maintaining Linux operating systems.

`You'll thrive here if`:

- You're comfortable owning the roadmap yourself.
- You own the outcome and you don't wait for permission to fix what's broken.
- You're comfortable making decisions with incomplete information and moving quickly anyway.
- You communicate clearly and directly across cultures, and you're thoughtful about how context shifts meaning across borders.

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne / Sydney, Australia. 原文: `You'll work from our Sydney or Melbourne office three days a week.`
- 2026-12-10 由 Ashby 公開 posting API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資料工程平台 (Spark, Airflow, dbt, 資料倉儲) | 領域 | 做 Spark + Airflow 資料管線專案 | 3-6 個月 |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 轉資安軌道; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 不值得轉向, 分數低且軌道不同.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 可靠度與事故處理 + 微服務與 API`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
