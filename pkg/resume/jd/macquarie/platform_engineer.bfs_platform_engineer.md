---
company: "Macquarie Group"
title: "Platform Engineer"
department: "BFS - Platform Engineer"
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "25126"
url: "https://recruitment.macquarie.com/en_US/careers/JobDetail?jobId=25126"
source: direct
posted: 2026-12-07
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 46
status: not_applied
status_updated: 2026-12-10
---
# Macquarie Group - Platform Engineer

[← 回到 Macquarie Group 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `46 / 100`
>
> `結論`: Macquarie Platform Engineer, 原文核心是 GCP 與 Kubernetes (GKE) 的端到端環境自動化, 履歷沒有 GCP, Kubernetes 只有部署層. 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 結構性缺口大, 見缺口分析, 不建議投.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `災備與資料遷移`: 跨資料中心災備框架 (binlog, RPO ≤1 分鐘, RTO 5 分鐘), 約 25 天線上零停機用戶級資料遷移.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
> - `訊息佇列與事件驅動`: Kafka / RocketMQ / RabbitMQ, 遷移時 MQ 推到 `100k QPS`, 自寫 EventBus 框架.
>
> `不符合的部分`:
>
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `GCP`: 履歷沒有 GCP 使用或認證, 只有 AWS Solutions Architect Associate.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `- Hybrid and flexible working arrangements, dependent on role`
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Macquarie Group |
| 職稱 (Title) | Platform Engineer |
| 部門 (Department) | BFS - Platform Engineer |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Mid |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `25126` |
| 原始連結 (Original Link) | [官方職缺頁](https://recruitment.macquarie.com/en_US/careers/JobDetail?jobId=25126) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-12-07 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Share - Email Join our PropertyIQ team, we are passionate about leveraging cloud engineering practices to deliver superior services. Our dedication to quality and continuous improvement is the cornerstone of our culture. We are doing great things which will revolutionise how our customers interact with us and our products. We are a global financial services group operating in 31 markets with 57 years of unbroken profitability. At Macquarie, you’re empowered to shape a career that is fulfilling and creates value. You will bring your insights and expertise to the task at hand and feel supported as you make your own kind of impact for a better f...

## 崗位職責 (Responsibilities)

`原頁沒有明確分節, 以下為原文全文 (已移除公司福利與平等機會等範本段落)`:


`Share`:


`Email`:

- Join our PropertyIQ team, we are passionate about leveraging cloud engineering practices to deliver superior services. Our dedication to quality and continuous improvement is the cornerstone of our culture. We are doing great things which will revolutionise how our customers interact with us and our products.
- We are a global financial services group operating in 31 markets with 57 years of unbroken profitability. At Macquarie, you’re empowered to shape a career that is fulfilling and creates value. You will bring your insights and expertise to the task at hand and feel supported as you make your own kind of impact for a better future.

`What role will you play?`:

- As a Platform Engineer, you will own the engineering foundations that every other development team builds on—from how we deploy and operate our services, to how we detect and respond to problems, to the tooling that makes all of it repeatable. You will stand up and automate environments end-to-end, build the automation that moves us forward as we evolve our platform, and own the frameworks that keep every release trustworthy. You will be the engineer other teams rely on when something foundational needs to just work.

`What you offer`:

- Cloud Platform & Kubernetes Expertise: Strong hands-on experience managing and scaling cloud infrastructure on Google Cloud Platform (GCP) and orchestrating containerized workloads utilizing Kubernetes (GKE).
- Platform Automation & Ownership: Proven capability to design, build, and maintain automation for standing up GCP and Kubernetes environments end-to-end, actively reducing manual toil and driving operational efficiency across development teams.
- CI/CD & Delivery Engineering: Hands-on expertise building and hardening secure, automated CI/CD pipelines (e.g., GitHub Actions, GitLab CI/CD) to ensure rapid, reliable, and repeatable deployments of containerized services.
- Platform Reliability & Observability: Practical experience building robust monitoring, alerting, and logging into GCP/Kubernetes environments from the ground up, leading structured incident response, and driving continuous improvement in operational maturity.
- Migration & Data Automation: Experience designing and implementing automated tooling to streamline system and data migrations, ensuring legacy workloads are transitioned to modern containerized platforms with minimal risk and manual intervention.
- Integration Engineering: Strong background integrating core systems and platform components—including API gateways, service meshes, event-driven architectures, and messaging queues—to enable highly reliable, decoupled architectures.
- AI-Assisted Engineering: Comfort operating in an AI-assisted engineering environment, leveraging modern tools (e.g., Claude, GitHub Copilot) to accelerate delivery speed while maintaining a strict focus on quality, security, and design standards.
- Collaborative Problem-Solving: Demonstrated ability to break down ambiguous, multi-system problems and solve them systematically in close, cross-functional collaboration with the wider engineering organization.
- We love hearing from anyone inspired to build a better future with us, if you're excited about the role or working at Macquarie we encourage you to apply.

`What we offer`:

- At Macquarie, you’re empowered to shape a career that’s rewarding in all the ways that matter most to you. Macquarie employees can access a wide range of benefits which, depending on employment type, include:
- 1 wellbeing leave day per year
- Up to 5 additional service bonus leave days per year
- Up to 20 weeks’ paid parental leave for primary caregivers along with 12 days of transition leave upon return to work, and 6 weeks’ paid leave for non-primary caregivers
- 2 days of paid volunteer leave and donation matching
- Up to 12 months’ gender affirmation leave, including 6 weeks’ paid leave
- Access to Employee Assistance Program and wellbeing benefits including skin and health checks, and flu vaccinations
- Access to a wide range of salary packaging options
- Access to a wide range of learning and development opportunities, including reimbursement for professional membership or subscription
- Hybrid and flexible working arrangements, dependent on role
- Reimbursement for work from home equipment

`About Banking and Financial Services`:

- Banking and Financial Services is our technology-driven retail bank. You will be part of a team that supports clients to achieve their full potential - whether that’s buying a home, growing a business or investing to manage wealth.

`Inclusion at Macquarie`:

- We are committed to providing an inclusive environment for all, where different experiences, skills and perspectives are valued and respected. Macquarie provides access to opportunities for all individuals regardless of race, colour, religion, sex, sexual orientation, national origin, age, disability, protected veteran status, genetic information, marital status, gender identity or any other characteristic or circumstance.
- We provide reasonable adjustments to individuals who may need support during the recruitment process and employment. If you require an adjustment, please let us know during the application process.

`Learn more about Macquarie`:


`Our people blog`:


`Our inclusive workplace`:


`Benefits and wellbeing`:


`Recruitment process`:


## 任職要求 (Requirements)

`硬性要求 (Must-have)` 與 `加分要求 (Preferred)`: 見上方崗位職責區的原文全文, 原頁沒有拆分.

`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia. 原文: `- Hybrid and flexible working arrangements, dependent on role`
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| GCP | 技能 | 做一個 GCP 上的小專案並考 ACE / Professional | 2-3 個月 |

`缺了會怎樣`: 可靠度 / 平台類職缺, 對上履歷的 99.99% SLO, on-call, 容量規劃與災備; Kubernetes 與 Terraform 只有部署層經驗, 不是平台擁有者. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 Kubernetes 平台擁有者經驗; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 不值得轉向, 分數低且軌道不同.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 可靠度與事故處理 + 災備與資料遷移`. 不可主張: GCP 經驗或認證; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
