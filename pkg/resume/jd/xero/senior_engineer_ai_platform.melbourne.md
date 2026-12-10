---
company: "Xero"
title: "Senior Engineer - AI Platform"
department: "Engineering"
role_type: ic
role_facing: internal
domain: data_ai
job_post_id: "c76dedbe-8de2-40ff-895a-fd34ebf3a855"
url: "https://jobs.ashbyhq.com/xero/c76dedbe-8de2-40ff-895a-fd34ebf3a855"
source: ashby
posted: 2026-12-09
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: bachelor_cs
score: 56
status: not_applied
status_updated: 2026-12-10
---
# Xero - Senior Engineer - AI Platform

[← 回到 Xero 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `56 / 100`
>
> `結論`: AI / ML 工程職缺, 履歷只有 GPU 推論排程與個人 Agent 專案, 缺模型訓練與 RAG 生產經驗. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
> - `部署工具鏈 (deploy-only)`: Docker, Kubernetes (Istio), Terraform, Argo CD GitOps 用於部署與 CI/CD, 不是平台擁有者.
>
> `不符合的部分`:
>
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `Our team is based primarily in Melbourne, with colleagues working remotely across Australia. We prefer Melbourne, but welcome applications from anywhere in Australia. We offer a hy...`
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Xero |
| 職稱 (Title) | Senior Engineer - AI Platform |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `ic` · `internal` · `data_ai` |
| 分軌 (Track) | `ai` |
| 職級 (Level) | Senior |
| 地點 (Location) | Melbourne, Australia |
| 職缺編號 (Job Post ID) | `c76dedbe-8de2-40ff-895a-fd34ebf3a855` |
| 原始連結 (Original Link) | [Ashby](https://jobs.ashbyhq.com/xero/c76dedbe-8de2-40ff-895a-fd34ebf3a855) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-12-09 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Senior Engineer, AI Platform (Launch Crew)

## 崗位職責 (Responsibilities)

- Every engineering team at Xero is working out how to build with AI. Launch Crew is the team that makes that safe, fast and repeatable. We own Xero's internal AI platform: the foundation that lets engineers (and increasingly non-engineers) create, deploy and run AI-powered features and fleets of AI agents at scale.
- As a Senior Engineer, you'll work in AI-native ways every day, shipping in small iterations and getting ideas into production quickly. You'll own the technically hard problems, run the platform in production, and lift the capability of the engineers around you. In a small team, you'll have real influence over architecture and direction, and you'll see your work adopted across Xero.

`The technical challenges`:

- The AI landscape moves fast, so the problems are as much about judgement as engineering. Five problems define the work:
- A platform engineers rely on: Build and run the capabilities teams depend on, including our gateway to large language model providers, evaluation and monitoring tooling, and a new platform for running AI agents that automate engineering work.
- Experiment to production: Turn ambiguous ideas into working solutions fast, then harden them. What we experiment with today often shapes the next roadmap.
- Speed without compromise: Balance rapid delivery with the reliability, security and governance expected of business-critical infrastructure.
- Platform thinking: Design generic, reusable capabilities that serve a wide range of internal teams and use cases, not just one. Treat internal engineers as your customers.
- Raising the bar: Help us find better ways of working with AI, and share what you learn so the whole team gets faster.

`What we build and run`:

- The AI gateway: The single route for Xero teams to access large language models, including model management, vendor integration and evaluation of new providers.
- Evaluation and observability: Tooling that tells teams whether their AI features are working, safe and cost effective.
- An agent platform: A new platform for running AI agents that automate engineering work, with an increasingly accessible experience for non-engineers.
- Production support: Keeping all of the above reliable, including maintenance, enabling and retiring models, and handling incidents as part of the team's on-call.

`Tools and tech`:

- You'll get early access to the latest AI tooling, including AI coding agents such as Claude Code, and the freedom to choose the right tool for the job. Our work spans cloud infrastructure on AWS, infrastructure as code, CI/CD, and the LLM and agent tooling that sits on top. Your job is to keep adding to that list.

`Impact`:

- First 90 days: You'll understand the AI platform's architecture, key services and the needs of the teams who use it. You'll be productive in our AI-native workflows and will have independently delivered a meaningful platform improvement into production. You'll have taken ownership of an area of the platform and joined the on-call rotation.
- First 12 months: You'll own and evolve a significant area of the platform, delivering reliable, production-ready capabilities that teams across Xero have adopted. You'll have led complex initiatives from design through to production, using AI-native development to cut delivery time without sacrificing quality. You'll have improved reliability, reduced operational overhead and technical debt, and helped other engineers become more effective through mentoring and shared practices.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Strong software engineering fundamentals, including system design and experience building and operating cloud-based platforms (AWS preferred), CI/CD and production operations
- Real, day-to-day use of AI coding agents to design, build and ship production software, with the judgement to review and reason about what they produce
- Experience running AI or LLM-powered systems in production, not just prototypes or personal projects
- Comfort with ambiguity and changing priorities, and the confidence to make sound decisions quickly, backed by clear rationale
- A collaborative, team-first approach. We often work in pairs and commit together to a direction once it's agreed
- Ownership beyond assigned tasks, and proactive communication that raises risks and blockers early
- Curiosity and a willingness to experiment, including letting go of work that no longer fits the business need
- Bonus: Python, Kubernetes, Docker or Terraform; LLM APIs and agent frameworks; LLM gateways, evaluation and observability tooling; experience building internal developer platforms; mentoring and cross-team influence.
- No specific degree, industry or career path is required. We value demonstrated capability and potential over pedigree, and we welcome applications from engineers in SaaS, cloud, developer tooling, platform engineering and beyond.

`How we work`:

- We're bold in our vision and pragmatic in execution. We deliver useful improvements early and often, and we use AI to learn faster and focus on higher value problems. Engineers stay accountable for what they ship, including quality and reliability. We collaborate openly, challenge ideas respectfully, and give everyone a voice. Engineers have genuine ownership of meaningful work and a say in technical decisions.

`Where we work`:

- Our team is based primarily in Melbourne, with colleagues working remotely across Australia. We prefer Melbourne, but welcome applications from anywhere in Australia. We offer a hybrid model that blends the flexibility of working from home with the collaboration of the office, including designated boost days in our office spaces, and we meet in person for a team offsite each year.

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne, Australia. 原文: `Our team is based primarily in Melbourne, with colleagues working remotely across Australia. We prefer Melbourne, but welcome applications from anywhere in Australia. We offer a hy...`
- 2026-12-10 由 Ashby 公開 posting API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: AI / ML 工程職缺, 履歷只有 GPU 推論排程與個人 Agent 專案, 缺模型訓練與 RAG 生產經驗. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 做 RAG + 評測專案; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `可靠度與事故處理 + 微服務與 API + AWS`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
