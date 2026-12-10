---
company: "Elastic"
title: "Senior Site Reliability Engineer (Hosted Infra)"
department: "Platform - Cross Team"
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "8166580"
url: "https://jobs.elastic.co/jobs?gh_jid=8166580&gh_jid=8166580"
source: greenhouse
posted: 2026-09-24
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 62
status: not_applied
status_updated: 2026-12-10
---
# Elastic - Senior Site Reliability Engineer (Hosted Infra)

[← 回到 Elastic 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `62 / 100`
>
> `結論`: Elastic 託管基礎設施 Senior SRE (雲上 Elasticsearch 服務), 對上 on-call 與可靠度; 缺口是 Kubernetes 平台擁有權, GCP 與 Python 主力. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `資料庫與快取`: MySQL / PostgreSQL / Redis / MongoDB / DynamoDB 實戰, 分片 (多以 user id), SQL 調校與索引設計.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
>
> `不符合的部分`:
>
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `LLM 應用 (RAG, 評測, 微調)`: 個人專案用過 MCP 與 Google GenAI ADK, 沒有 RAG, 向量搜尋或 Agent 評測的生產經驗.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 刊登日 2026-09-24 已超過 60 天, 但官方頁面抓取當日 (2026-12-10) 仍列出; 投遞前要確認仍開放.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Elastic |
| 職稱 (Title) | Senior Site Reliability Engineer (Hosted Infra) |
| 部門 (Department) | Platform - Cross Team |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Senior |
| 地點 (Location) | Australia |
| 職缺編號 (Job Post ID) | `8166580` |
| 原始連結 (Original Link) | [Greenhouse](https://jobs.elastic.co/jobs?gh_jid=8166580&gh_jid=8166580) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-09-24 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Elastic, the Search AI Company, enables everyone to find the answers they need in real time, using all their data, at scale — unleashing the potential of businesses and people. The Elastic Search AI Platform, used by more than 50% of the Fortune 500, brings together the precision of search and the intelligence of AI to enable everyone to accelerate the results that matter. By taking advantage of all structured and unstructured data — securing and protecting private information more effectively — Elastic’s complete, cloud-based solutions for search, security, and observability help organizations deliver on the promise of AI.

## 崗位職責 (Responsibilities)

- We are Cloud Infrastructure SREs that integrate, scale, and evolve multi-cloud infrastructure across 4 Cloud Service Providers, 70+ globally distributed regions, and tens of thousands of hosts to power Elastic Cloud. We tackle hard problems at scale through automation, Infrastructure as Code (IaC), configuration management, and purpose-built software that eliminates toil and improves reliability.
- We're also a team that grows people as well as systems. If that challenge genuinely excites you, we'd love to hear from you.
- Engineering software to automate large-scale systems — building internal tools and services, not just running scripts.
- Optimizing the reliability and lifecycle of hosts across multiple cloud providers.
- Strengthening our observability posture — crafting alerting and monitoring systems that drive incident prevention over incident response.
- Scaling global infrastructure and evolving the infrastructure management processes to meet growing demand.
- Contributing to code reviews, sharing your work, planning what we need to do next, and both mentoring and being mentored by teammates.
- Being part of a balanced SRE on-call rotation: responding to incidents, improving runbooks, participating in postmortems, and championing reliability improvements.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Production experience operating large-scale cloud compute (hundreds of hosts or more) via automated workflows.
- Deep experience with Linux systems — you are at home in the terminal debugging at the OS level.
- Experience building software with Golang. You are also comfortable reviewing others' code and offering constructive feedback.
- Proficiency working with containerized workloads in production.
- A customer-first, systems-thinking approach to operational problems — you care about root causes, not just symptoms.
- Comfortable working across time zones in both real-time and asynchronous contexts.
- You contribute clear and maintainable documentation such as software designs, runbooks, architecture diagrams/decisions, postmortems, etc...
- You communicate project status regularly and clearly, flag blockers early, and follow through on action items.
- A sensible approach to AI integration — identifying where AI tools genuinely reduce operational burden and embedding them into workflows without adding complexity.

`加分要求 (Preferred)` — 原文加分區:

- Production experience with any of: Terraform/OpenTofu, Puppet/OpenVox, Ansible, Argo CD, Argo Workflows, CUE, Docker, Kubernetes, Ubuntu, or Ubuntu Live Patch.
- Experience being on-call during incidents and using observability tools (e.g. Elastic Stack, Graphite, Prometheus, Influx) to diagnose issues, quantify impact, and confirm mitigations.
- Hands-on experience engineering solutions with the Elastic Stack.

`Additional Information - We Take Care of Our People`:

- As a distributed company, diversity drives our identity. Whether you’re looking to launch a new career or grow an existing one, Elastic is the type of company where you can balance great work with great life. Your age is only a number. It doesn’t matter if you’re just out of college or your children are; we need you for what you can do.
- We strive to have parity of benefits across regions and while regulations differ from place to place, we believe taking care of our people is the right thing to do.
- Competitive pay based on the work you do here and not your previous salary
- Health coverage for you and your family in many locations
- Ability to craft your calendar with flexible locations and schedules for many roles
- Generous number of vacation days each year
- Increase your impact - We match up to $2000 (or local currency equivalent) for financial donations and service
- Up to 40 hours each year to use toward volunteer projects you love
- Embracing parenthood with minimum of 16 weeks of parental leave
- Different people approach problems differently. We need that. Elastic is an equal opportunity employer and is committed to creating an inclusive culture that celebrates different perspectives, experiences, and backgrounds. Qualified applicants will receive consideration for employment without regard to race, ethnicity, color, religion, sex, pregnancy, sexual orientation, gender perception or identity, national origin, age, marital status, protected veteran status, disability status, or any other basis protected by federal, state or local law, ordinance or regulation.
- We welcome individuals with disabilities and strive to create an accessible and inclusive experience for all individuals. To request an accommodation during the application or the recruiting process, please email candidate_accessibility@elastic.co. We will reply to your request within 24 business hours of submission.
- Applicants have rights under Federal Employment Laws, view posters linked below: Family and Medical Leave Act (FMLA) Poster; Pay Transparency Nondiscrimination Provision Poster; Employee Polygraph Protection Act (EPPA) Poster and Know Your Rights (Poster)
- Elasticsearch develops and distributes technology and information that is subject to U.S. and other countries’ export controls and licensing requirements for individuals who are located in or are nationals of the following sanctioned countries and regions: Belarus, Cuba, Iran, North Korea, Syria, or Russia, including the Ukrainian territories annexed by Russia (The Crimea region of Ukraine, The Donetsk People's Republic (DNR), The Luhansk People's Republic (LNR), Kherson or Zaporizhzhia). If you are located in or are a national of one of the listed countries or regions, an export license may be required as a condition of your employment in this role. Please note that national origin and/or nationality do not affect eligibility for employment with Elastic.
- Please see here for our Privacy Statement.

`其他條件 (Other)`:

- 地點 / 出勤: Australia.
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| LLM 應用 (RAG, 評測, 微調) | 技能 | 做一個含 RAG 與評測的專案 | 2-4 個月 |

`缺了會怎樣`: 可靠度 / 平台類職缺, 對上履歷的 99.99% SLO, on-call, 容量規劃與災備; Kubernetes 與 Terraform 只有部署層經驗, 不是平台擁有者. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 Kubernetes 平台擁有者經驗; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 分散式系統與高流量 + 可靠度與事故處理`. 不可主張: RAG, 向量搜尋, Agent 評測或模型訓練經驗; C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
