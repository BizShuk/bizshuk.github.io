---
company: "GovTech"
title: "Senior Data Engineer, Data Platform, Singpass"
department: "Data Platform, Singpass"
role_type: ic
role_facing: internal
domain: security
job_post_id: "4007476201"
url: "https://jobs.careers.gov.sg/jobs/greenhouse/4007476201"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: null
score: 75
status: not_applied
status_updated: 2026-12-07
---

# GovTech - Senior Data Engineer, Data Platform, Singpass

[← 回到 GovTech 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `75 / 100`
>
> `結論`: 資深 IC, 分軌 `infra`. 硬性要求達標但有領域或工具缺口, 值得投, 需準備說法. 依 2026-12-07 規則評分: 履歷已列語言完整給分, 其他非硬性語言給 80%, Kubernetes 與 Terraform 只算部署使用. 命中: `訊息佇列`, `CI/CD`, `可觀測性`, `on-call / SLO`, `分散式系統`, `帶人與 code review`. 主要缺口: LLM / RAG / 代理系統的生產舉證只有個人專案; 詐欺 / 風控領域沒有直接經驗; 公共部門領域與合規流程.
>
> `符合的部分`:
>
> - `Have experience designing and operating event-driven architectures, messaging systems, and/or stream-processing systems.`: ByteDance 承載 Kafka / RocketMQ 訊息, 最高 100k QPS.
>
> - `Develop robust data ingestion and processing pipelines with strong guarantees around data quality, freshness, availability, and integrity.`: CI/CD: Droi 的 Jenkins, Docker, Kubernetes 流程, TSMC 的 Argo CD GitOps 與 Azure DevOps, Terraform, Ansible.
>
> - `Understand data platform concepts such as ingestion, transformation, storage, data modelling, data quality, governance, observability, and data lifecycle management.`: DataDog, Prometheus, Grafana, EFK, Jaeger 追蹤皆在履歷.
>
> - `Can reason about distributed-system challenges including scalability, fault tolerance, consistency, reliability, and performance.`: 履歷技能欄列有 on-call 與事故處理, SLO / SLA; ByteDance 設定 99.99% 可用性 SLO.
>
> - `Have strong software engineering fundamentals and experience building production-grade distributed or data-intensive systems.`: ByteDance 錢包資料層, 全球約 5M QPS / 單資料中心約 2M QPS, 跨資料中心備援與資料遷移.
>
> - `Are comfortable making and communicating technical trade-offs through architecture discussions, design documents, and code reviews.`: Change Healthcare 管 5 人並建立 code review 標準, 約 100 位面試; ByteDance Tech Lead; TSMC 擔任技術專案管理與 AI 平台架構.
>
> `不符合的部分`:
>
> - LLM / RAG / 代理系統的生產舉證只有個人專案 (`舉證`).
>
> - 詐欺 / 風控領域沒有直接經驗 (`舉證`).
>
> - 公共部門領域與合規流程 (政府採購, 公共服務, 機構相關系統) 沒有直接經驗 (`舉證`).
>
> `投遞前必問`:
>
> - 日常是平台建置還是維運值班; Kubernetes 與 Terraform 是否要求叢集擁有權.
>
> - 合約型態 (永久或定期合約) 與所屬機構的實際團隊.


## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | GovTech |
| 職稱 (Title) | Senior Data Engineer, Data Platform, Singpass |
| 部門 (Department) | Data Platform, Singpass |
| 角色類型 (Role Type) | `ic` · `internal` · `security` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 地點 (Location) | Singapore |
| 職缺編號 (Job Post ID) | `4007476201` |
| 原始連結 (Original Link) | <https://jobs.careers.gov.sg/jobs/greenhouse/4007476201> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未載明 |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

- The Government Technology Agency (GovTech) is the lead agency driving Singapore’s Smart Nation initiatives and public sector digital transformation. As the Centre of Excellence for Infocomm Technology and Smart Systems (ICT & SS), GovTech develops the Singapore Government’s capabilities in Data Science & Artificial Intelligence, Application Development, Smart City Technology, Digital Infrastructure, and Cybersecurit…
- At GovTech, we offer you a purposeful career to make lives better, where we empower our people to master their craft through continuous learning and development opportunities.
- Play a part in Singapore’s vision to build a Smart Nation and embark on your meaningful journey to build tech for public good.
- Learn more about GovTech at tech.gov.sg.
- We build Singpass, Singapore’s national digital identity system, one of the most critical and widely used digital platforms in the country. Singpass enables authentication, authorisation, digital signatures, corporate identity through Corppass, government-verified data sharing through Myinfo, and secure transactions across government and private-sector services.
- The Data Platform team builds and operates the foundational data capabilities that power Singpass products and services. Our platform enables secure, reliable, and scalable data ingestion, processing, governance, and analytics, supporting use cases such as operational intelligence, fraud detection, real-time decision-making, business intelligence, and data-driven product innovation.

## 崗位職責 (Responsibilities)

- Design, build, and operate scalable data platforms and distributed data systems that support both real-time and batch workloads.
- Build and evolve event-driven architectures and stream-processing systems, modelling complex event flows to support fraud detection, product insights, business intelligence, and real-time capabilities.
- Develop robust data ingestion and processing pipelines with strong guarantees around data quality, freshness, availability, and integrity.
- Design platform capabilities that make it easier and safer for engineering, data, and product teams to consume and work with data.
- Build observability and telemetry to monitor platform health, including data freshness, schema drift, pipeline performance, failures, and other DataOps signals.
- Diagnose complex production issues across applications, data pipelines, infrastructure, and distributed systems, and address their root causes.
- Design and evolve architectures that meet stringent requirements for security, reliability, resilience, scalability, and maintainability.
- Write secure, high-quality, production-ready code and contribute to strong engineering standards through design reviews and code reviews.
- Improve developer experience through better tooling, automation, platform abstractions, and engineering workflows.
- Manage technical debt and continuously improve the reliability, performance, and operability of the platform.
- Work closely with software engineers, data scientists, product managers, cybersecurity specialists, and other teams to translate product and operational needs into scalable technical solutions.
- Provide technical leadership for complex data platform initiatives from design through production.
- Lead architecture and technical design discussions, helping teams navigate trade-offs across scalability, reliability, security, performance, and delivery.
- Establish and champion engineering and DataOps best practices across the platform.
- Identify opportunities to simplify architectures, strengthen platform capabilities, and improve engineering productivity.
- Mentor engineers and raise engineering standards through technical guidance, design reviews, code reviews, and knowledge sharing.
- Influence technical decisions beyond your immediate area and collaborate across teams on shared platform and architecture challenges.
- Support technical hiring and contribute to building engineering capability within Singpass.
- Working on Singpass means working on infrastructure where security, reliability, and trust are non-negotiable. You will have the opportunity to solve challenging distributed data problems while building capabilities that directly support Singapore's national digital identity ecosystem.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求段:

- We value strong engineering fundamentals and technical judgment over experience with any particular technology.
- Have strong software engineering fundamentals and experience building production-grade distributed or data-intensive systems.
- Have experience designing and operating event-driven architectures, messaging systems, and/or stream-processing systems.
- Understand data platform concepts such as ingestion, transformation, storage, data modelling, data quality, governance, observability, and data lifecycle management.
- Can reason about distributed-system challenges including scalability, fault tolerance, consistency, reliability, and performance.
- Understand how to design systems for both real-time and batch data-processing workloads.
- Build systems with strong operational practices, including monitoring, alerting, incident response, and observability.
- Think carefully about security, privacy, and data governance when designing systems that handle sensitive information.
- Have strong debugging and problem-solving skills and are comfortable investigating complex problems across multiple layers of a system.
- Are comfortable making and communicating technical trade-offs through architecture discussions, design documents, and code reviews.
- Take ownership of systems beyond implementation, including deployment, operations, reliability, and continuous improvement.
- Communicate effectively and collaborate across engineering, product, data, cybersecurity, and other stakeholder groups.
- Mentor other engineers and help raise the technical bar of the wider engineering team.
- Experience with technologies or concepts such as Kafka or other event-streaming platforms, stream processing, cloud data infrastructure, data lakes or warehouses, schema management, DataOps, feature stores, and large-scale distributed systems would be valuable, although we do not expect candidates to have worked with every technology.
- What it is like working here
- Security and Reliability First – Singpass handles critical national infrastructure and sensitive data, requiring strong engineering discipline and thoughtful risk management.
- Engineering Ownership – Engineers influence architecture and product direction and own systems throughout their lifecycle.
- Platform Mindset – We build reusable capabilities that enable other teams to move faster and more safely, rather than solving each data problem independently.
- Data at Scale – You will work on systems supporting high-volume event streams, operational data, analytics, and real-time use cases.
- Technical Depth – Senior engineers are expected to stay close to architecture, design, code, and production systems while providing technical leadership.
- Continuous Improvement – We use operational metrics, incidents, DataOps signals, and engineering feedback to continuously improve our systems and ways of working.
- We champion flexible work arrangements (subject to your job role) and trust you to manage your time to deliver your best.
- Learn more about life inside GovTech at go.gov.sg/GovTechCareers.

`加分要求 (Preferred)` — 原文加分段:

- 原文沒有獨立的加分項.

`其他條件 (Other)`:

- 地點: Singapore. 新加坡 PR 不需簽證或擔保.

## 我的對位敘事 (Positioning Angle)

先講與 JD 最貼近的事實: ByteDance 承載 Kafka / RocketMQ 訊息, 最高 100k QPS. 再講規模與可靠性: ByteDance 錢包資料層約 5M QPS, 99.99% SLO. 弱點要主動處理: LLM / RAG / 代理系統的生產舉證只有個人專案. 不宣稱履歷沒有的經驗.
