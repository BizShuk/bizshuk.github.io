---
company: "Block"
title: "Software Engineer, Financial Platform - Issuing"
department: "10414 Engineering - Fintech Platform"
role_type: ic
role_facing: internal
domain: payments
job_post_id: "5369947008"
url: "http://block.xyz/careers/jobs/5369947008?gh_jid=5369947008"
source: greenhouse
posted: 2026-08-11
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 3
education: bachelor_cs
score: 66
status: not_applied
status_updated: 2026-12-10
---
# Block - Software Engineer, Financial Platform - Issuing

[← 回到 Block 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `66 / 100`
>
> `結論`: Block Financial Platform - Issuing 後端 (Kotlin / Java 類, 卡片發行平台), 技術面與支付資料層相鄰, 但卡片發行是領域缺口. 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 硬性要求大致達標, 有領域或技術缺口, 值得投, 需準備領域說法.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
>
> `不符合的部分`:
>
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `發卡 / 卡組織 (card issuing)`: 履歷沒有卡片發行, 卡組織或 EMV 經驗, 錢包與對帳只是相鄰.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `Every benefit we offer is designed with one goal: empowering you to do the best work of your career while building the life you want. Remote work, medical insurance, flexible time...`
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
> - 刊登日 2026-08-11 已超過 60 天, 但官方頁面抓取當日 (2026-12-10) 仍列出; 投遞前要確認仍開放.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Block |
| 職稱 (Title) | Software Engineer, Financial Platform - Issuing |
| 部門 (Department) | 10414 Engineering - Fintech Platform |
| 角色類型 (Role Type) | `ic` · `internal` · `payments` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Mid |
| 地點 (Location) | Melbourne, Australia |
| 職缺編號 (Job Post ID) | `5369947008` |
| 原始連結 (Original Link) | [Greenhouse](http://block.xyz/careers/jobs/5369947008?gh_jid=5369947008) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 3+ 年 (原文) |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-08-11 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

It all started with an idea at Block in 2013. Initially built to take the pain out of peer-to-peer payments, Cash App has gone from a simple product with a single purpose to a dynamic ecosystem, developing unique financial products, including Afterpay/Clearpay, to provide a better way to send, spend, invest, borrow and save to our 50+ million monthly active customers. We want to redefine the world’s relationship with money to make it more relatable, instantly available, and universally accessible. Today, Cash App has thousands of employees working globally across office and remote locations, with a culture geared toward innovation, collaborat...

## 崗位職責 (Responsibilities)

- At Block, we strive to build the best financial products in the world. The Financial Platform Issuing team owns the card issuing platform that serves every Block brand — powering Cash App Card, the largest card program of all, alongside Square Card and the new programs Block launches next. We run the full lifecycle of a card: issuance, fulfillment, and activation; real-time transaction authorization and processing across card networks, digital wallet provisioning, 3-D Secure authentication and the disputes systems. When a customer taps their card at a register, our systems decide the outcome in milliseconds, around the clock, in partnership with card networks and bank partners.
- As a software engineer on the Issuing server engineering team, you will design, build, and operate the services that power these card experiences, through close collaboration with your team and partner disciplines. You'll own well-scoped features end to end — from design through testing, launch, and operation — and grow your scope as you go. The things you build will run at a massive scale and directly shape how millions of customers across Block spend their money every day.

`As a member of the team, you'll`:

- Partner closely with your team to design, develop, test, ship, and maintain features across card issuance, transaction processing, and disputes
- Write high-quality, well-tested code, and participate actively in design reviews and code reviews
- Design and implement systems that work within our microservice and event-driven architectures, with the reliability and correctness that moving money demands
- Participate in operational ownership of tier-0 financial systems, including on-call, incident response, and postmortems
- Demonstrate AI fluency by leveraging AI-powered tools throughout the development lifecycle to improve velocity and quality, while applying sound judgment in their use
- Hold your teammates — and yourself — to high engineering standards
- Learn from and support other engineers through code reviews and technical discussions

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- 3+ years of software development or equivalent experience
- Experience building and maintaining production software systems, and delivering well-scoped projects or features end-to-end (design, build, test, ship, operate) with guidance from more experienced engineers
- Drive to find flaws in a system with many moving parts and take whatever steps are necessary to fix them
- A growth mindset and an appetite for solving open-ended and ambiguous problems
- Demonstrated AI fluency, including experience using AI-powered developer tools and the ability to critically evaluate and responsibly apply their outputs
- Strong communication and collaboration skills
- Bachelor's Degree or Diploma in Computer Science, Computer Engineering, Software Engineering, or equivalent experience

`Technologies We Use and Teach`:

- Java, Kotlin
- AWS
- HTTP, JSON, gRPC, Protocol Buffers
- Hibernate, Aurora, MySQL, DynamoDB, Redis
- Kafka, event-driven architecture, microservices
- Datadog
- Buildkite, Gradle
- AI agents and tooling (Goose, Claude, MCP
- We’re working to build a more inclusive economy where our customers have equal access to opportunity, and we strive to live by these same values in building our workplace. Block is an equal opportunity employer evaluating all employees and job applicants without regard to identity or any legally protected class. We will consider qualified applicants with arrest or conviction records for employment in accordance with state and local laws and “fair chance” ordinances.
- We believe in being fair, and are committed to an inclusive interview experience, including providing reasonable accommodations to disabled applicants throughout the recruitment process. We encourage applicants to share any needed accommodations with their recruiter, who will treat these requests as confidentially as possible. Want to learn more about what we’re doing to build a workplace that is fair and square? Check out our I+D page.
- While there is no specific deadline to apply for this role, U.S. roles are typically open for an average of 55 days before being filled by a successful candidate. Please refer to the date listed at the top of this job page for when this role was first posted.

`Application Guidelines`:

- Candidates may submit up to 9 active applications within a 60-day period. Reapplications to the same role are accepted 90 days after a previous application has been reviewed.

`Use of AI in Our Hiring Process`:

- We may use automated AI tools to evaluate job applications for efficiency and consistency. These tools comply with local regulations, including bias audits, and we handle all personal data in accordance with state and local privacy laws.
- Contact us here with hiring practice or data usage questions.
- Every benefit we offer is designed with one goal: empowering you to do the best work of your career while building the life you want. Remote work, medical insurance, flexible time off, retirement savings plans, and modern family planning are just some of our offering. Check out our other benefits at Block.
- Block, Inc. (NYSE: XYZ) builds technology to increase access to the global economy. Each of our brands unlocks different aspects of the economy for more people. Square makes commerce and financial services accessible to sellers. Cash App is the easy way to spend, send, and store money. Afterpay is transforming the way customers manage their spending over time. TIDAL is a music platform that empowers artists to thrive as entrepreneurs. Bitkey is a simple self-custody wallet built for bitcoin. Proto is a suite of bitcoin mining products and services. Together, we’re helping build a financial system that is open to everyone.

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne, Australia. 原文: `Every benefit we offer is designed with one goal: empowering you to do the best work of your career while building the life you want. Remote work, medical insurance, flexible time...`
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 可靠度與事故處理 + Java / Spring`. 不可主張: 卡片發行 / 卡組織經驗; C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
