---
company: "Canva"
title: "Staff Production Engineer"
department: "Information Technology"
role_type: staff_ic
role_facing: internal
domain: cloud_platform
job_post_id: "6000000001378909"
url: "https://jobs.smartrecruiters.com/Canva/6000000001378909-staff-production-engineer"
source: direct
posted: 2026-09-06
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 64
status: not_applied
status_updated: 2026-12-10
---
# Canva - Staff Production Engineer

[← 回到 Canva 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `64 / 100`
>
> `結論`: Canva Staff Production Engineer (可靠度與生產環境), 對上 SLO / on-call / 容量與事故處理; Kubernetes 平台擁有權是缺口. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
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
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 刊登日 2026-09-06 已超過 60 天, 但官方頁面抓取當日 (2026-12-10) 仍列出; 投遞前要確認仍開放.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Canva |
| 職稱 (Title) | Staff Production Engineer |
| 部門 (Department) | Information Technology |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Staff |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `6000000001378909` |
| 原始連結 (Original Link) | [官方職缺頁](https://jobs.smartrecruiters.com/Canva/6000000001378909-staff-production-engineer) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-09-06 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Company Description

## 崗位職責 (Responsibilities)

- Join the team redefining how the world experiences design.

`Hey, g'day, kia ora, 你好, hallo, vítejte!`:

- Thanks for stopping by. We know job hunting can be a little time consuming and you're probably keen to find out what's on offer, so we'll get straight to the point.
- The Production Engineering team sits at the intersection of software engineering and the hardest reliability problems in Canva's infrastructure. Writing software that changes how production behaves at 240M MAUs and growing.
- The strategic bet is a different model entirely. Canva's own take on what production reliability looks like, built for how we work. Senior software engineers embedded long-term in the areas that carry the most technical risk, working shoulder to shoulder with product teams, close enough to the roadmap to shape how it lands in production before the problems compound. Not operationalising systems. Not running alerts. Writing software that changes how production behaves.
- The engineers who do this work well have gone deep in systems most people only operate. They can walk into a codebase they didn't write, understand what's actually happening at scale, win the technical respect of the team they're embedded with, and then improve the software to make it more reliable, more efficient, and more resilient.

`At the moment, this role is focused on`:

- Owning an engagement area: Taking long-term accountability for one of Canva's highest-risk technical domains, sharding core data stores, resource utilisation, distributed systems challenges at scale embedded alongside the team that owns it.
- Writing production software: The work is code, not process. Instrumenting, refactoring, rebuilding the pieces that cause problems at scale. You're a software engineer first; the reliability outcome at scale is what you're optimising for.
- Collaboration: Opportunity to pair, mentor and learn from fellow production engineers
- Customer First: Striving for fewer incidents, faster recovery, lower severity, latency that bends in the right direction. Taking pride in moving needle metrics, that positively impacts the quality of the customer experience.
- Platform contributions: Where you see a pattern that needs a shared capability, you bring it back, not to own it indefinitely, but to seed the platform work that scales beyond your engagement.
- Compounding at the system layer: One engineer who truly understands a system can change how every other engineer builds on top of it. That's the leverage in this role and why the archetype matters more than the domain.
- What success looks like: As a secondee, developing trusted relationship with your team. Guiding them towards shipping at velocity, with more confidence and less toil.

`You’re probably a match`:

- We'd love to hear from you if you fit one or more of these. You don't need to meet all of them, but the more the better and if you join the team, we're invested in helping you grow.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Production at scale: Owned reliability work within large-scale distributed systems. When things broke, you wrote the fix, not the ticket.
- Embedded delivery: Previously worked as an engineer embedded in or partnering closely with a product or feature team, not siloed in a platform org that throws tools over the fence.
- JVM or systems depth: You've built real things in Java, Go, Rust, C++, or a comparable systems language at production scale; commercial depth, not academic familiarity. We're language-flexible for the right engineer, but you need to show up and win the technical duel in the first meeting
- Distributed systems in practice: Navigated sharding, replication, failure modes, consistency tradeoffs in real systems.
- Debugging large codebases: Ability to parachute into an unfamiliar codebase, orient quickly, find where the problem actually lives, and fix it.
- Influence without authority: Proven to have made things better in systems through wisdom and trust.

`Technical knowledge`:

- Networking Depth: You know the network stack and what traffic looks like a scale.
- Linux internals: Enough kernel-level understanding to reason about what's actually happening when a system misbehaves process scheduling, memory, I/O, network stack.
- Distributed systems patterns: Consistent hashing, leader election, consensus, backpressure, circuit breakers.
- Observability tooling: You've instrumented systems for real, built the tracing, the dashboards, the alerting that actually tells you what's wrong. You understand the difference between causal and symtom based alerting and know what a good SLO looks like
- Containerisation and orchestration: Kubernetes at production scale, you understand what happens at the scheduler level.
- Performance analysis: You've profiled JVM applications or systems-level processes, found the thing nobody was looking at, and fixed it in a way that lasted.
- Cloud infrastructure: AWS at meaningful depth, so you understand how they behave under load and at the edges.
- Incident response in practice: You've been on-call in a serious production environment and have opinions about what good incident management actually looks like.

`加分要求 (Preferred)` — 原文加分區:

- Enterprise SaaS background: You've done this specific kind of work at an org that's done it well. You know what "production engineering" means when it's not just a job title.
- JVM internals: You've tuned GC and profiled threads in production.
- Multi-region or sharding experience: You've been involved in a data store migration or multi-region architecture where getting it wrong was not an option.
- eBPF or kernel instrumentation: Production experience is valuable experience.

`About the Group and Team`:

- Join the Production Engineering Group at Canva, where our mission is to make every system that powers Canva fast, reliable, and ready for the next scale. Infra owns the infrastructure layer that every other team builds on: compute, storage, networking, developer experience, and reliability.
- The Reliability Platform subgroup is where Canva thinks seriously about the technical risk that comes with operating at hundreds of millions of users. It's a group with broad scope, from the tooling that helps teams run incidents well, to the engineering work that stops incidents from happening in the first place.
- Production Engineering sits within Reliability Platform. A small team of senior software engineers embedded in Canva's highest-risk technical areas, working alongside the product and infrastructure teams who own those systems for a long-term engagements. When it works, other teams ship more confidently and the incidents that do happen resolve faster and hurt less.

`What’s in it for you?`:

- Achieving our crazy big goals motivates us to work hard — and we do — but you'll experience lots of moments of magic, connectivity and fun woven throughout life at Canva, too. We also offer a range of benefits to set you up for every success in and outside of work.

`Here's a taste of what's on offer`:

- Equity packages — we want our success to be yours too
- Inclusive parental leave policy that supports all parents & carers
- An annual Vibe & Thrive allowance to support your wellbeing, social connection, office setup & more
- Flexible leave options that empower you to be a force for good, take time to recharge and supports you personally

`Other stuff to know?`:

- We see AI as a powerful amplifier of creativity and technology at Canva. We're evolving how we assess AI skills in our Technology hiring experience — you'll tackle interactive, real-time challenges that reflect the kind of work we do. In some interviews, you may also be asked to solve a problem using an AI tool to show how you approach challenges with tech by your side.
- We make hiring decisions based on your experience, skills and passion, as well as how you can enhance Canva and our culture.

`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia.
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |

`缺了會怎樣`: 可靠度 / 平台類職缺, 對上履歷的 99.99% SLO, on-call, 容量規劃與災備; Kubernetes 與 Terraform 只有部署層經驗, 不是平台擁有者. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 Kubernetes 平台擁有者經驗; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `Go + 分散式系統與高流量 + 可靠度與事故處理`. 不可主張: C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
