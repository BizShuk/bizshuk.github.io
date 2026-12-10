---
company: "Binance"
title: "Platform Engineer (CI/CD & Developer Productivity) - Fully Remote"
department: "Infra Service"
role_type: ic
role_facing: internal
domain: crypto
job_post_id: "5041039101"
url: "https://job-boards.eu.greenhouse.io/binance/jobs/5041039101"
source: greenhouse
posted: 2026-12-01
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 3
education: null
score: 64
status: not_applied
status_updated: 2026-12-10
---
# Binance - Platform Engineer (CI/CD & Developer Productivity) - Fully Remote

[← 回到 Binance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `64 / 100`
>
> `結論`: Binance CI/CD 與開發者生產力平台 (Go / Python / Java 擇一, 排程, 佇列), 對上後端與部署流程經驗; 另需 Coding Agent 平台與 GitHub Actions / Jenkins 內部原理. 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `Go`: Go 是近年主力語言 (ByteDance Kitex / gRPC 微服務).
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
>
> `不符合的部分`:
>
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `LLM 應用 (RAG, 評測, 微調)`: 個人專案用過 MCP 與 Google GenAI ADK, 沒有 RAG, 向量搜尋或 Agent 評測的生產經驗.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `- Remote-first, work-from-home arrangement (may vary depending on the nature of the role and team)`
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Binance |
| 職稱 (Title) | Platform Engineer (CI/CD & Developer Productivity) - Fully Remote |
| 部門 (Department) | Infra Service |
| 角色類型 (Role Type) | `ic` · `internal` · `crypto` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Mid |
| 地點 (Location) | Australia; Hong Kong; Malaysia; New Zealand; Singapore; Taiwan |
| 職缺編號 (Job Post ID) | `5041039101` |
| 原始連結 (Original Link) | [Greenhouse](https://job-boards.eu.greenhouse.io/binance/jobs/5041039101) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 3+ 年 (原文) |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-12-01 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Binance is a leading global blockchain ecosystem behind the world’s largest cryptocurrency exchange by trading volume and registered users. We are trusted by 300+ million people in 100+ countries for our industry-leading security, user fund transparency, trading engine speed, deep liquidity, and an unmatched portfolio of digital-asset products. Binance offerings range from trading and finance to education, research, payments, institutional services, and more. Our mission is to increase the freedom of money and financial access for people around the world.

## 崗位職責 (Responsibilities)

- Design and develop the in-house CI/CD platform, including pipeline orchestration, task scheduling, build caching, and release controls, to support company-wide build and deployment needs.
- Integrate toolchains such as GitHub Actions, Jenkins, and internal CI systems, and design standardized pipeline templates to reduce onboarding and maintenance costs for product teams.
- Build platform APIs, CLI tools, and plugins to package common infrastructure operations into self-service capabilities for developers.
- Build elastic build infrastructure on public cloud and Kubernetes (Runner / Agent scheduling), and continuously optimize build speed, stability, and cost.
- Establish platform observability and engineering efficiency metrics (such as build duration, failure rate, and DORA metrics) to drive continuous improvement.
- Design, evolve, and maintain the internal Coding Agent platform, including agent runtime environments, tool and permission integration, and connectivity with CI/CD and code repositories, to enable AI use cases such as code review, build failure diagnosis, and automated fixes.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- 3+ years of backend or platform engineering experience, including DevOps / CI/CD related work.
- Proficient in at least one of Go, Python, or Java, with the ability to independently design and build backend services.
- Familiar with the principles and extensibility of CI/CD tools such as GitHub Actions and Jenkins, beyond basic configuration and usage.
- Strong system design skills, with understanding of distributed task scheduling, queues, caches, and common backend architectures.
- Solid DevOps fundamentals:
- Familiar with at least one major public cloud and common services such as compute, containers, storage, IAM, container registry, and load balancing
- Experience with Terraform or other IaC tools for modular infrastructure management
- Familiar with Kubernetes and Docker, and able to troubleshoot common cluster and container issues (scheduling, networking, storage)
- Understanding of cloud networking basics such as VPC, subnet, security groups, NAT, DNS, and load balancers
- Familiar with Linux and shell scripting, with basic monitoring and log troubleshooting skills (Prometheus, Grafana, ELK, etc.)
- Strong product mindset and communication skills, with the ability to design platform features from a developer experience perspective.

`加分要求 (Preferred)` — 原文加分區:

- Experience building in-house CI/CD systems or internal developer platforms (IDP)
- Experience developing GitHub custom Actions, Jenkins plugins, or Kubernetes Operators
- Familiar with GitOps tools such as Argo CD, and Helm / Kustomize
- Experience with Coding Agent / LLM applications or platforms, such as agent sandbox runtime, MCP / tool integration, prompt and context engineering
- Strong security awareness, including secret management, least-privilege IAM, OIDC short-lived credentials, image scanning, SBOM, and artifact signing
- Public cloud certifications or CKA / CKAD
- Open-source contributions or technical sharing experience

`Why Binance`:

- Shape the future of finance
- Collaborate with world-class talent in a user-centric global organization with a flat structure
- Tackle challenging projects in a fast-paced and innovative enviornment with autonomy
- Thrive in a results-driven workplace with opportunities for career growth and continuous learning
- Competitive salary and company benefits
- Remote-first, work-from-home arrangement (may vary depending on the nature of the role and team)
- Binance is committed to being an equal opportunity employer. We believe that having a diverse workforce is fundamental to our success.
- By submitting a job application, you acknowledge that you have read our Candidate Privacy Notice.
- We may use artificial intelligence (AI) tools to support parts of the hiring process, such as reviewing applications, analyzing resumes, or assessing responses and identifying potential inconsistencies or verification signals in application materials based on available information. These tools assist our recruitment team but do not replace human judgment. Final hiring decisions are ultimately made by humans. If you would like more information about how your data is processed, please contact us.

`其他條件 (Other)`:

- 地點 / 出勤: Australia; Hong Kong; Malaysia; New Zealand; Singapore; Taiwan. 原文: `- Remote-first, work-from-home arrangement (may vary depending on the nature of the role and team)`
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| LLM 應用 (RAG, 評測, 微調) | 技能 | 做一個含 RAG 與評測的專案 | 2-4 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: 可靠度 / 平台類職缺, 對上履歷的 99.99% SLO, on-call, 容量規劃與災備; Kubernetes 與 Terraform 只有部署層經驗, 不是平台擁有者. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 Kubernetes 平台擁有者經驗; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + Go + Java / Spring`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); RAG, 向量搜尋, Agent 評測或模型訓練經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
