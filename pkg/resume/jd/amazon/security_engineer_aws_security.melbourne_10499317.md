---
company: "Amazon"
title: "Security Engineer, AWS Security"
department: "Systems, Quality, & Security Engineering / team-aws-security"
role_type: ic
role_facing: internal
domain: security
job_post_id: "10499317"
url: "https://www.amazon.jobs/en/jobs/10499317/security-engineer-aws-security"
source: direct
posted: 2026-08-12
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 2
education: null
score: 30
status: not_applied
status_updated: 2026-12-10
---
# Amazon - Security Engineer, AWS Security

[← 回到 Amazon 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `30 / 100`
>
> `結論`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 結構性缺口大, 見缺口分析, 不建議投. 原文要求澳洲公民, 永久居民或安全審查, 使用者不具澳洲工作權, 直接不符.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
> - `訊息佇列與事件驅動`: Kafka / RocketMQ / RabbitMQ, 遷移時 MQ 推到 `100k QPS`, 自寫 EventBus 框架.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
>
> `不符合的部分`:
>
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `澳洲公民 / 安全審查`: 原文明示要求, 使用者不具澳洲工作權.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 原文簽證 / 工作權相關敘述 (原文): `Applicants must be Australian citizens and hold or be eligible to obtain an Australian Government Security Clearance with the ability to successfully complete an Organisational Suitability Assessment. More information re...`
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
> - 刊登日 2026-08-12 已超過 60 天, 但官方頁面抓取當日 (2026-12-10) 仍列出; 投遞前要確認仍開放.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Amazon |
| 職稱 (Title) | Security Engineer, AWS Security |
| 部門 (Department) | Systems, Quality, & Security Engineering / team-aws-security |
| 角色類型 (Role Type) | `ic` · `internal` · `security` |
| 分軌 (Track) | `security` |
| 職級 (Level) | Mid |
| 地點 (Location) | Melbourne, Australia |
| 職缺編號 (Job Post ID) | `10499317` |
| 原始連結 (Original Link) | [官方職缺頁](https://www.amazon.jobs/en/jobs/10499317/security-engineer-aws-security) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 2+ 年 (原文) |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-08-12 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Applicants must be Australian citizens and hold or be eligible to obtain an Australian Government Security Clearance with the ability to successfully complete an Organisational Suitability Assessment. More information regarding security clearances can be found at https://www.agsva.gov.au/. Amazon Web Services (AWS) is the leading cloud service provider, providing virtualised infrastructure, storage, networking, messaging, and many other services to customers all over the world. AWS runs a globally distributed environment, operating at massive levels of scale. Businesses, from start-ups to enterprises to large government customers, run their o...

## 崗位職責 (Responsibilities)

- Performing security event monitoring, incident management and response.
- Develop, tune, and maintain SIEM detections, dashboards, and correlation rules
- Conduct proactive threat hunting and analysis to identify suspicious behaviour
- Investigate, respond and be the escalation point for security alerts and incidents
- Support the integration and optimisation of security data sources within SIEM platforms
- Contribute to continuous improvement of SOC processes and automation initiatives including authoring SOC SOP’s and runbooks.
- Apply frameworks such as MITRE ATT&CK and NIST in concert with the ISM and PSPF to guide security operations.
- Perform on-call duties as required, out of business hours.
- Hold or be able to attain an Australian Government Security Vetting Agency clearance (see https://www1.defence.gov.au/security/clearances)

`A day in the life`:


`A typical day for a Security Engineer may involve`:

- Responding to new detections: Monitor security alerts in real-time, investigate suspicious activities by analysing logs and network traffic, determine if incidents are legitimate threats or false positives, and coordinate immediate response actions including containment and remediation when threats are confirmed.
- Write security detections: Develop and implement custom detection rules based on emerging threat intelligence, tune existing security signatures to reduce false positives while maintaining coverage, and create automated alerts for specific attack patterns or indicators of compromise relevant to the organization's environment.
- Threat hunt: Proactively search through network logs, endpoint data, and system activities for signs of advanced persistent threats that may have evaded automated detection systems, using threat intelligence feeds and behavioural analysis to identify potential security breaches before they cause significant damage.
- Work with service teams on security issues: Collaborate with IT, network, and application teams to remediate identified vulnerabilities, coordinate security patches and system hardening efforts, provide security guidance during incident response, and ensure proper implementation of security controls across all infrastructure components.
- Generate metrics and dashboards: Create and maintain security performance indicators including incident response times, threat detection rates, and system availability metrics, develop executive-level reports summarizing security posture and trends, and build real-time dashboards for continuous monitoring of security operations effectiveness.

`About the team`:

- AWS values diverse experiences. Even if you do not meet all of the preferred qualifications and skills listed in the job description, we encourage candidates to apply. If your career is just starting, hasn’t followed a traditional path, or includes alternative experiences, don’t let it stop you from applying.

`Why Amazon Security`:

- At Amazon, security is central to maintaining customer trust and delivering delightful customer experiences. Our organization is responsible for creating and maintaining a high bar for security across all of Amazon’s products and services. We offer talented security professionals the chance to accelerate their careers with opportunities to build experience in a wide variety of areas including cloud, devices, retail, entertainment, healthcare, operations, and physical stores.
- The team is comprised of security professionals with a cross section of national security and private sector experience, providing a range of perspectives required for creative problem solving. We value diversity of thought, creativity, and a strong Bias for Action and Earn Trust. We believe that there are no "perfect" security solutions and we develop and iterate using a continuous improvement process.

`Work/Life Balance`:

- We value work-life harmony. Achieving success at work should never come at the expense of sacrifices at home, which is why we strive for flexibility as part of our working culture. When we feel supported in the workplace and at home, there’s nothing we can’t achieve.

`Inclusive Team Culture`:

- AWS values curiosity and connection. Our employee-led and company-sponsored affinity groups promote inclusion and empower our people to take pride in what makes us unique. Our inclusion events foster stronger, more collaborative teams. Our continual innovation is fueled by the bold ideas, fresh perspectives, and passionate voices our teams bring to everything we do.

`Mentorship & Career Growth`:

- We’re continuously raising our performance bar as we strive to become Earth’s Best Employer. That’s why you’ll find endless knowledge-sharing, mentorship and other career-advancing resources here to help you develop into a better-rounded professional.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Knowledge of networking protocols such as HTTP(S), DNS, and TCP/IP
- Experience in security operations, risk management, and incident response
- Experience that includes strong analytical skills, attention to detail, and effective communication abilities
- Experience with SIEM tools (e.g., Splunk, Microsoft Sentinel, Sumo Logic, or similar).

`加分要求 (Preferred)` — 原文加分區:

- 2+ years experience as a SOC Analyst or Defensive Cyber Role.
- Demonstrated experience and application of incident response, threat detection, and security monitoring high security environments.
- Strong technical working knowledge of key security domains, e.g Cryptography, Identity & Access Management and Application Security.
- Experience with AWS products and service

`Acknowledgement of country`:

- In the spirit of reconciliation Amazon acknowledges the Traditional Custodians of country throughout Australia and their connections to land, sea and community. We pay our respect to their elders past and present and extend that respect to all Aboriginal and Torres Strait Islander peoples today.

`IDE statement`:

- Amazon is an equal opportunity employer and does not discriminate on the basis of protected veteran status, disability, or other legally protected status.
- Our inclusive culture empowers Amazonians to deliver the best results for our customers. If you have a disability and need a workplace accommodation or adjustment during the application and hiring process, including support for the interview or onboarding process, please visit https://amazon.jobs/content/en/how-we-hire/accommodations for more information. If the country/region you’re applying in isn’t listed, please contact your Recruiting Partner.

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne, Australia.
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |

`缺了會怎樣`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 轉資安軌道; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 不值得轉向, 分數低且軌道不同.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 可靠度與事故處理 + AWS`. 不可主張: C++ / Rust 生產經驗. 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
