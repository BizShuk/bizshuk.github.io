---
company: "GovTech"
title: "Senior/ Software Engineer, AI Programme"
department: "AI Programme"
role_type: ic
role_facing: internal
domain: data_ai
job_post_id: "4010266201"
url: "https://jobs.careers.gov.sg/jobs/greenhouse/4010266201"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: null
score: 70
status: not_applied
status_updated: 2026-12-07
---

# GovTech - Senior/ Software Engineer, AI Programme

[← 回到 GovTech 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `70 / 100`
>
> `結論`: 資深 IC, 分軌 `business`. 硬性要求達標但有領域或工具缺口, 值得投, 需準備說法. 依 2026-12-07 規則評分: 履歷已列語言完整給分, 其他非硬性語言給 80%, Kubernetes 與 Terraform 只算部署使用. 命中: `Python`, `AWS`, `K8s / Terraform (部署層)`, `Docker / Linux`, `CI/CD`, `可觀測性`. 主要缺口: 履歷未列語言; LLM / RAG / 代理系統的生產舉證只有個人專案; 前端框架.
>
> `符合的部分`:
>
> - `Strong engineering fundamentals and fluency in TypeScript or Python (we mostly write React and Node on the front, Python and Node behind it, Postgres, AWS)`: 履歷列有 Python (腳本與簡單功能測試); 敘事不寫成生產主力, 通用 Python 要求算命中.
>
> - `Working knowledge of containers, CI/CD and infrastructure as code (Terraform or similar), or the appetite to pick them up quickly`: Kubernetes (Istio) 與 Terraform 只到部署使用 (Droi, TSMC), 不主張叢集擁有權.
>
> - `Reliability with data that belongs to the public`: 履歷技能欄列有 on-call 與事故處理, SLO / SLA; ByteDance 設定 99.99% 可用性 SLO.
>
> - `Practical experience with LLM APIs, tool calling, retrieval or agentic workflows is welcome. Strong engineering and real curiosity will beat an AI-heavy CV with nothing shipped behind it`: AI Engineer (2026/06~) 的個人專案: 跨供應商 Agent SDK, 多個模型, 兩個語音代理原型 (屬個人專案, 非企業生產).
>
> - `Understanding of authentication, authorisation and careful data handling, which matter more than usual when an agent is the one holding the credentials`: Change Healthcare 的 JWT, KMS in Jenkins CI, Fortify 修補.
>
> `不符合的部分`:
>
> - 履歷未列語言 (Scala / Rust / Kotlin / TypeScript 擇要), 依規則給 80% (`技能`).
>
> - LLM / RAG / 代理系統的生產舉證只有個人專案 (`舉證`).
>
> - 前端框架 (React / Angular / Vue) 近年沒有生產舉證 (React 為 Change Healthcare 時期) (`舉證`).
>
> - 前端主力技術 (React / Angular / Vue / TypeScript 多項並列), 履歷前端舉證集中在 2012-2015 與 Change Healthcare 時期 (`舉證`).
>
> - 公共部門領域與合規流程 (政府採購, 公共服務, 機構相關系統) 沒有直接經驗 (`舉證`).
>
> `投遞前必問`:
>
> - 合約型態 (永久或定期合約) 與所屬機構的實際團隊.


## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | GovTech |
| 職稱 (Title) | Senior/ Software Engineer, AI Programme |
| 部門 (Department) | AI Programme |
| 角色類型 (Role Type) | `ic` · `internal` · `data_ai` |
| 分軌 (Track) | `business` (產品與應用開發) |
| 地點 (Location) | Singapore |
| 職缺編號 (Job Post ID) | `4010266201` |
| 原始連結 (Original Link) | <https://jobs.careers.gov.sg/jobs/greenhouse/4010266201> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未載明 |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

- GovTech is the lead agency driving Singapore’s Smart Nation initiatives and public sector digital transformation. As the Centre of Excellence for Infocomm Technology and Smart Systems (ICT & SS), GovTech develops the Singapore Government’s capabilities in Data Science & Artificial Intelligence, Application Development, Smart City Technology, Digital Infrastructure, and Cybersecurity.
- At GovTech, we offer you a purposeful career to make lives better where we empower our people to master their craft through robust learning and development opportunities all year round.
- Play a part in Singapore’s vision to build a Smart Nation and embark on your meaningful journey to build tech for public good. Join us to advance our mission and shape your future with us today!
- Learn more about GovTech at tech.gov.sg.
- The AI Programme builds shared AI infrastructure that agencies can run in production, instead of rebuilding the same foundations independently. It sits within Government Digital Products, and it owns a small number of central products that a lot of other people's work now depends on.
- Three of them shape the job. There's the agent surface public officers use to get through the day: it reaches into their mail, their documents and their case systems, so it has to be quick, honest about what it just did on their behalf, and safe to point at real records. Underneath sits the developer platform, where teams across government bring their own agents, MCP servers and skills and move them into production…

## 崗位職責 (Responsibilities)

- The AI Programme builds shared AI infrastructure that agencies can run in production, instead of rebuilding the same foundations independently. It sits within Government Digital Products, and it owns a small number of central products that a lot of other people's work now depends on.
- Three of them shape the job. There's the agent surface public officers use to get through the day: it reaches into their mail, their documents and their case systems, so it has to be quick, honest about what it just did on their behalf, and safe to point at real records. Underneath sits the developer platform, where teams across government bring their own agents, MCP servers and skills and move them into production…
- Building an agent demo is easy now, and that's fine, because it means the hard parts have moved. Most of what we work on lives after the demo. An agent decides to call a tool that sends an email on someone's behalf, and the approval gate for that has to be enforced by the runtime, not requested politely in a system prompt. A tool loop needs a stop condition that doesn't depend on the model deciding it's done. Token…
- You'll work across all of it: the surfaces officers see, the runtime underneath, the platform other engineers build on, and the unglamorous business of keeping the whole thing up. Your user is a public officer with something to finish today. Your customer is often another engineering team in another agency.
- Build and run the surfaces officers use daily. Streaming, approval interrupts, resumable sessions, and interfaces that stay readable when an agent is doing four things at once
- Build the runtime beneath them: tool orchestration, approval gates enforced in code, loop limits, per-turn tool filtering, memory and checkpointing, model routing and fallback
- Work on the platform half, where the job is to let other teams onboard their own agents, MCP servers, skills and models, with the policy checks and promotion workflows that let them move to production safely and repeatedly
- Extend the shared capability APIs (speech, vision, document extraction) and keep them fast and cheap enough that agencies reach for them instead of building their own
- Integrate with what government already runs: identity, mail and calendar, document stores, agency line-of-business systems, the existing CI/CD pipelines
- Instrument the things you'll want to argue about later. Tool call traces, latency, error taxonomies, cost per team and per feature
- Build evaluation into delivery, so changing a prompt, a tool or a model becomes a measurable decision instead of an argument
- Run it. Deployments, incidents, capacity, cost, and the support queue of officers who found the case nobody thought of
- Work with agency teams as users and as builders, and turn the third bespoke request into a platform feature
- Take part in security and privacy reviews on the assumption that these systems get audited, because they do
- You want the thing you wrote to be used by someone doing real work the next morning
- You're interested in what happens after launch, not only up to it
- The constraints (classification, audit trails, approvals, cost accountability) read to you as design problems rather than obstacles to route around
- You have a view on what belongs in a prompt and what belongs in the backend, and you'll defend it
- You'd rather ship something narrow and run it properly than demo something broad
- You use agentic coding tools every day and have opinions about where they help and where they quietly cost you
- You can talk to a policy officer in the morning and debug a streaming protocol after lunch
- You expect the model layer to change under you every few months, and you design so that's survivable

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求段:

- We're deliberately open on background. This is a broad role, and the strongest signal is something you built, shipped and then had to keep running, not a number of years.
- Strong engineering fundamentals and fluency in TypeScript or Python (we mostly write React and Node on the front, Python and Node behind it, Postgres, AWS)
- Comfort moving across frontend, backend, data and cloud rather than settling into one layer
- Something you've taken end to end: designed it, built it, deployed it, watched it break, fixed it
- Working knowledge of containers, CI/CD and infrastructure as code (Terraform or similar), or the appetite to pick them up quickly
- Understanding of authentication, authorisation and careful data handling, which matter more than usual when an agent is the one holding the credentials
- Practical experience with LLM APIs, tool calling, retrieval or agentic workflows is welcome. Strong engineering and real curiosity will beat an AI-heavy CV with nothing shipped behind it
- Fluency with agentic development tools such as Claude Code, Codex or Cursor
- Writing you'd be happy to put in front of someone who will never read the code
- Reliability with data that belongs to the public
- Useful, but genuinely not expected: evaluation harnesses for AI systems, MCP server authoring, streaming protocols (SSE, WebSockets), managed agent runtimes on AWS or GCP, Kubernetes, observability stacks, or any prior public sector work.
- If you've built one substantial thing you're proud of and can walk us through the decisions inside it, we'd like to talk. You don't need to have worked on AI systems before.
- Users from the first week, across agencies with genuinely different needs and maturity
- An unusual split, where you build the platform and also build on it, so you live with your own abstractions
- Ownership from design through operations, and the autonomy that has to come with it
- Work on production problems in agent systems: tool orchestration, governance, memory, evaluation and cost control under real audit and reliability constraints
- Colleagues across GovTech's AI Practice, Government Technology Office and product teams, and a mandate broad enough that good work travels
- Support to stay hands-on: learning budget, conferences, and time to go deep on the parts of this that nobody has settled yet

`加分要求 (Preferred)` — 原文加分段:

- 原文沒有獨立的加分項.

`其他條件 (Other)`:

- 地點: Singapore. 新加坡 PR 不需簽證或擔保.

## 我的對位敘事 (Positioning Angle)

先講與 JD 最貼近的事實: 履歷列有 Python (腳本與簡單功能測試); 敘事不寫成生產主力, 通用 Python 要求算命中. 再講規模與可靠性: ByteDance 錢包資料層約 5M QPS, 99.99% SLO. 弱點要主動處理: 履歷未列語言 (Scala / Rust / Kotlin / TypeScript 擇要), 依規則給 80%. 不宣稱履歷沒有的經驗.
