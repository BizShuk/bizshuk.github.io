---
company: "Visa"
title: "Director of Performance Engineering"
department: ""
role_type: director
role_facing: internal
domain: payments
job_post_id: "MCF-2026-2165378"
url: "https://www.mycareersfuture.gov.sg/job/information-technology/director-performance-engineering-visa-worldwide-fe841bed1dfd12fa48f22373a3afad21"
source: mycareersfuture
posted: 2026-12-04
expiry: 2026-12-25
fetched: 2026-12-07
created: 2026-12-07
min_years: 10
education: master_cs
score: 70
status: not_applied
status_updated: 2026-12-07
---
# Visa - Director of Performance Engineering

[← 回到 Visa 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `70 / 100`
>
> `結論`: Visa 效能工程總監. 10 年 (碩士 8 年), 效能工程與容量規劃, 高可用分散式, 可觀測性排錯, 壓測方法, 都能用 2x 壓測 (單機房 200 萬 QPS) 與受限資源下擴容 50% 對位. 扣分是 Director 職級與 LoadRunner 等工具.
>
> `符合的部分`:
>
> - 年資: JD 提到 `10` 年級距, 履歷 12+ 年軟體工程, 碩士 CS.
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 錢包與交易一致性: ByteDance 錢包資料層的對帳, 交易一致性與跨資料中心交易資料備援; 另有清算結算服務重試造成鎖競爭事故的排查.
> - 微服務: 微服務治理, gRPC 與 Kitex, 共用框架.
> - 可靠性: DataDog / Prometheus / Grafana, Jaeger, on-call, SLO / SLA 與事故處理.
> - 跨機房: ByteDance 跨資料中心備援框架與 EU 資料遷移, 受限資源下擴容約 `50%`.
>
> `不符合的部分`:
>
> - Director 職級: Visa 的 Director 常是資深 IC 或小團隊主管, 但職稱仍高於 Tech Lead, 要問帶人範圍.
> - LoadRunner 等效能測試工具: 沒有明確紀錄.
> - 專職效能工程與容量規劃: 是專案經驗, 不是專職.
>
> `風險與紅旗`:
>
> - 職缺來自 MyCareersFuture, Visa 官方 Workday 當日對本機回 Cloudflare 驗證 (429), 未能比對官方頁.
>
> `投遞前必問`:
>
> - 職級與帶人範圍.
> - 官方 Workday 編號與是否仍開放.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Visa |
| 職稱 (Title) | Director of Performance Engineering |
| 部門 (Department) | 未標 |
| 角色類型 (Role Type) | `director` · `internal` · `payments` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 職級 (Level) | Director |
| 地點 (Location) | 新加坡 |
| 職缺編號 (Job Post ID) | `MCF-2026-2165378` |
| 原始連結 (Original Link) | [官方頁](https://www.mycareersfuture.gov.sg/job/information-technology/director-performance-engineering-visa-worldwide-fe841bed1dfd12fa48f22373a3afad21) |
| 薪酬 (Package) | SGD 21000-25000 / 月 (MCF 公開) |
| 最低年資 (Min Experience) | 10 年 |
| 學歷要求 (Min Qualification) | 資訊碩士 (或學士加 10 年) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-12-04 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

官方頁未另寫團隊介紹, 見職責原文.

## 崗位職責 (Responsibilities)

原文:

- The Open Visa Net (OVN) organization provides the technology services that enable Visa's mission-critical core payment systems. Within OVN, Visa Resolve Online (VROL) is a critical global platform supporting the dispute transaction lifecycle for financial institutions around the world.
- We are looking for a deeply technical, hands-on Director of Performance Engineering to help shape the next generation of performance, scalability and resilience for VROL.
- This is not a traditional performance testing leadership role. You will combine deep expertise in performance engineering, distributed systems and platform architecture with strong engineering leadership. Working across Architecture, Product, Engineering and Production teams, you will define how VROL engineers for performance at scale, from understanding real-world production workloads and system behavior to building predictive performance, capacity and resiliency capabilities.
- This is an opportunity to transform Performance Engineering into a strategic engineering capability spanning distributed systems, microservices, observability, capacity engineering, resilience and chaos engineering, while building and developing a high-performing engineering team.
- Define and drive the Performance Engineering strategy for VROL, establishing how performance, scalability, capacity and resilience are engineered across the platform.
- Build production-realistic performance capabilities by using telemetry and workload patterns to model real-world traffic and system behavior in non-production environments.
- Establish and advance chaos and resilience engineering, proactively identifying system weaknesses and validating the platform's ability to withstand failure scenarios.
- Engineer for scale across distributed systems and microservices architectures, identifying performance constraints across applications, APIs, databases, middleware, infrastructure and networks.
- Use observability, monitoring, logs, metrics and production telemetry to diagnose complex performance issues and translate insights into architectural and engineering improvements.
- Remain hands-on with technology, working alongside engineers to investigate performance degradation, analyze system behavior and solve complex platform-level problems.
- Shape non-functional requirements early in the engineering lifecycle, including latency, throughput, availability, scalability, resilience and capacity.
- Explore how AI and modern engineering techniques can improve performance analysis, diagnostics, workload modelling and optimization.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- 10 years of relevant work experience with a Bachelor's Degree or 8 years of relevant work experience with an Advanced degree (e.g. Masters/MBA/JD/MD) or 3 years relevant work experience with a PhD
- Experience in Performance Engineering and Capacity Planning of highly available and scalable application infrastructure.
- Demonstrable experience engineering high-scale, highly available distributed systems, with strong understanding of throughput, latency, scalability, resilience and capacity.
- Deep technical expertise across performance engineering, distributed systems, microservices and infrastructure architecture.
- Experience diagnosing complex production performance issues using observability, monitoring, telemetry, logs, metrics and system-level analysis.
- Strong understanding of performance and resilience testing approaches, workload modelling, capacity planning and non-functional requirements.
- Experience with modern performance engineering tools and frameworks; exposure to tools such as LoadRunner and open-source performance/load-testing technologies is valuable.
- Demonstrated ability to operate as a hands-on technical leader, moving effectively between engineering detail, architectural decisions and executive-level discussions.
- Strong leadership and influencing skills, with the ability to challenge assumptions, make bold, data-informed decisions and drive transformation across teams.
- Demonstrated experience building, mentoring or technically leading high-caliber engineering teams.
- Experience in one or more of the following will be particularly valuable:
- Hyperscale consumer, payments, financial-services or other always-on transaction platforms.
- Chaos engineering, site reliability engineering or resilience engineering.
- High-concurrency, low-latency distributed systems.
- Performance engineering for large-scale microservices environments.
- Large-scale observability and production telemetry.
- AI-enabled performance analysis or AI-system performance.
- We recognize that exceptional technical leaders can come from different career paths. If you combine deep distributed-systems and performance engineering expertise with the ability to lead engineers and influence technology direction at scale, we encourage you to apply.
- Qualified applicants will receive consideration for employment without regard to race, color, religion, sex, national origin, sexual orientation, gender identity, disability or protected veteran status. Visa will also consider for employment qualified applicants with criminal histories in a manner consistent with EEOC guidelines and applicable local law.

`加分要求 (Preferred)` — 原文:

- (官方頁未列)

`其他條件 (Other)`:

- 2026-12-07 以 MyCareersFuture 公開 API 取回全文, 當日仍在列. `source` 寫 `mycareersfuture`.

## 我的對位敘事 (Positioning Angle)

主軸走 `共用框架 + 跨機房備援 + 可觀測性 + 容量規劃`. Kubernetes 與 Terraform 只講部署使用, 不主張平台或叢集所有權.
