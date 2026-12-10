---
company: "Elastic"
title: "Site Reliability Engineer, Platform Infrastructure"
department: "Platform - SRE"
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "8457046"
url: "https://jobs.elastic.co/jobs?gh_jid=8457046&gh_jid=8457046"
source: greenhouse
posted: 2026-12-07
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 5
education: null
score: 64
status: not_applied
status_updated: 2026-12-10
---
# Elastic - Site Reliability Engineer, Platform Infrastructure

[← 回到 Elastic 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `64 / 100`
>
> `結論`: Elastic Platform Infrastructure SRE (Go, Python, Terraform 管理 Serverless 底層), 對上 Go, Terraform 與 on-call; 缺口是 Kubernetes 叢集擁有權, GCP 與 Python. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `Go`: Go 是近年主力語言 (ByteDance Kitex / gRPC 微服務).
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `資料庫與快取`: MySQL / PostgreSQL / Redis / MongoDB / DynamoDB 實戰, 分片 (多以 user id), SQL 調校與索引設計.
>
> `不符合的部分`:
>
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
> - `GCP`: 履歷沒有 GCP 使用或認證, 只有 AWS Solutions Architect Associate.
> - `資料工程平台 (Spark, Airflow, dbt, 資料倉儲)`: 履歷資料工作偏 OLTP 資料層與離線回補協作, 沒有 Spark / Airflow / dbt 資料平台實作.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Elastic |
| 職稱 (Title) | Site Reliability Engineer, Platform Infrastructure |
| 部門 (Department) | Platform - SRE |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Mid |
| 地點 (Location) | Australia; India |
| 職缺編號 (Job Post ID) | `8457046` |
| 原始連結 (Original Link) | [Greenhouse](https://jobs.elastic.co/jobs?gh_jid=8457046&gh_jid=8457046) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 5+ 年 (原文) |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-12-07 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Elastic, the Search AI Company, enables everyone to find the answers they need in real time, using all their data, at scale — unleashing the potential of businesses and people. The Elastic Search AI Platform, used by more than 50% of the Fortune 500, brings together the precision of search and the intelligence of AI to enable everyone to accelerate the results that matter. By taking advantage of all structured and unstructured data — securing and protecting private information more effectively — Elastic’s complete, cloud-based solutions for search, security, and observability help organizations deliver on the promise of AI.

## 崗位職責 (Responsibilities)

- Platform Infrastructure provides the infrastructure, tooling, processes and services that more than a thousand Elastic engineers depend on. We are about 110 people across ten teams in three groups: Core Infrastructure, Reliability Engineering, and Engineering Productivity & Developer Experience. We run the multi-cloud platform underneath Elastic Cloud Hosted and Serverless, the shared Kubernetes platform other Elastic teams build on, the observability estate that shows Cloud engineers what production is doing, and the release path the whole Elastic Stack ships through.
- As an SRE here, you take an engineering approach to the reliability of distributed systems that run across multiple cloud providers and regions. You write the Go, Python, and Terraform that replaces manual work, you carry the on-call rotation for what your team runs, and you work with engineers developing Cloud-Hosted and Serverless solutions to close the gaps you find.
- Elastic is expanding its Serverless offering, and most of what we build sits underneath it. Current work includes packing hundreds of customer projects onto shared clusters, PrivateLink and static IPs, new regions, a single identity layer across the stack, and new government regions. We are also replacing manually managed services with code-managed systems, which lets the platform grow without the on-call load growing with it.
- Your team owns its systems end to end, and you plan and deliver projects together with the engineers around you.
- Plan and deliver projects on your team’s roadmap together with your teammates, and lead the work as the DRI when a project is yours.
- Operate and harden the infrastructure that other Elastic engineers depend on, managed as code with Terraform, Go and Python.
- Build tools and services that remove manual work.
- Work with AI coding agents to write, test and review code and to speed up operational work, and check what they produce with the same care as any other change.
- Carry the on-call rotation for what your team runs, drive incidents to resolution and write RCAs that lead to lasting fixes.
- Improve observability, runbooks and documentation so the on-call load gets lighter over time.
- Review your teammates’ code and designs, join incident reviews, and act as a second set of eyes on production changes to critical infrastructure.
- Raise risks and ideas without being asked, and mentor engineers with less experience.
- Give feedback to the Elastic product teams on the features that reach our systems first.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- 5+ years in SRE, platform engineering or infrastructure engineering, including real-time operating what you built.
- Experience with Terraform at multi-workspace scale.
- Strong software engineering fundamentals in Go or Python, the languages most of what we build is written in.
- Extensive experience carrying on-call, resolving incidents under pressure and writing RCAs that hold up under review.

`How You Work`:

- You take an ambiguous project, come back with a plan and bring the team along as you deliver it.
- You say when an estimate or a sequence is wrong before the team commits to it.
- You write clearly, because we work across nine time zones and the work happens in tickets and channels.
- You stay calm when something is broken, communicate while you work and write the follow-up that stops it happening again.
- You reason about distributed systems, including how they fail and how they recover.
- You use AI coding agents in your daily work and judge what they produce critically.

`加分要求 (Preferred)` — 原文加分區:

- The experience below helps us decide which team fits you best.
- Deep Linux systems knowledge and containerized workloads in production.
- Kubernetes in production, including controller and operator development, and GitOps or Kubernetes-native tooling such as ArgoCD, Helm, Kyverno or Crossplane.
- Cloud provider networking, so VPCs, peering, Private Link and load balancing.
- Host and fleet operations at scale, with configuration management such as Puppet or Ansible.
- The Elastic Stack in production, for example debugging a red cluster, a hot-node JVM problem or a shard allocation that went wrong.
- Secrets management with Vault, and access tooling such as Teleport.
- Regulated environments such as FedRAM or GovCloud.
- Capacity, cost and utilization work where you reasoned about trade-offs with real data.
- Build and release systems, supply chain security and artifact signing.
- Internal developer platform or tooling work where adoption mattered.
- OpenTelemetry, or having built the collection layer for somebody else’s telemetry.
- Data pipelines and warehousing, such as ETL, dbt or BigQuery at a scale where cost and correctness both mattered.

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

`其他條件 (Other)`:

- 地點 / 出勤: Australia; India.
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |
| GCP | 技能 | 做一個 GCP 上的小專案並考 ACE / Professional | 2-3 個月 |
| 資料工程平台 (Spark, Airflow, dbt, 資料倉儲) | 領域 | 做 Spark + Airflow 資料管線專案 | 3-6 個月 |

`缺了會怎樣`: 可靠度 / 平台類職缺, 對上履歷的 99.99% SLO, on-call, 容量規劃與災備; Kubernetes 與 Terraform 只有部署層經驗, 不是平台擁有者. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 Kubernetes 平台擁有者經驗; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + Go + 分散式系統與高流量`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); GCP 經驗或認證; C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
