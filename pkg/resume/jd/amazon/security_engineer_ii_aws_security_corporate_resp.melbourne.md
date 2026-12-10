---
company: "Amazon"
title: "Security Engineer II, AWS Security Corporate Response"
department: "Systems, Quality, & Security Engineering / team-aws-security"
role_type: ic
role_facing: internal
domain: security
job_post_id: "10583500"
url: "https://www.amazon.jobs/en/jobs/10583500/security-engineer-ii-aws-security-corporate-response"
source: direct
posted: 2026-10-19
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: bachelor_cs
score: 50
status: not_applied
status_updated: 2026-12-10
---
# Amazon - Security Engineer II, AWS Security Corporate Response

[← 回到 Amazon 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `50 / 100`
>
> `結論`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
>
> `不符合的部分`:
>
> - `LLM 應用 (RAG, 評測, 微調)`: 個人專案用過 MCP 與 Google GenAI ADK, 沒有 RAG, 向量搜尋或 Agent 評測的生產經驗.
> - `工作流引擎 (Temporal 等)`: 履歷沒有 Temporal / DBOS 等工作流引擎經驗.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `- Experience performing detection engineering in a dedicated or hybrid capacity supporting incident response and threat intelligence operations`
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Amazon |
| 職稱 (Title) | Security Engineer II, AWS Security Corporate Response |
| 部門 (Department) | Systems, Quality, & Security Engineering / team-aws-security |
| 角色類型 (Role Type) | `ic` · `internal` · `security` |
| 分軌 (Track) | `security` |
| 職級 (Level) | Mid |
| 地點 (Location) | Melbourne, Australia |
| 職缺編號 (Job Post ID) | `10583500` |
| 原始連結 (Original Link) | [官方職缺頁](https://www.amazon.jobs/en/jobs/10583500/security-engineer-ii-aws-security-corporate-response) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-10-19 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

AWS Corporate Security Response is looking for a Security Engineer who thrives at the intersection of hands-on incident response and intelligent automation. You must think like both an attacker and a defender — understanding adversary tradecraft to detect, investigate, and disrupt threats across Amazon's corporate infrastructure at massive scale. You'll investigate active threats — malware campaigns, phishing attacks, credential compromise, and novel attack patterns — while simultaneously shaping an agentic investigation platform that scales our response capability beyond what any human team could achieve alone. You will independently lead se...

## 崗位職責 (Responsibilities)

- Lead High Severity security investigations end-to-end: acknowledge, investigate with depth (not speed), document as you go, and own through resolution
- Triage High Severity candidates — promote decisively when indicators are clear, downgrade with documented rationale when they're not
- Analyze open source threat intelligence — these reports contain temporal IOCs that decay with age, making rapid validation and proactive blocking critical
- Author and validate agent investigation user stories, ensuring autonomous investigations match human-quality rigor
- Design and test guardrails and policies — think about how attackers would evade detection, how edge cases produce incorrect results, and how agents might fail in ways developers didn't anticipate
- Build tactical scripts, detection rules, and response automations that address immediate operational gaps — then drive their transition into scalable agentic capabilities
- Participate in a global on-call rotation: own the queue for your shift, monitor operational health, and maintain readiness
- Execute clean shift handoffs: document active investigations, flag anomalies observed during your shift, and explicitly transfer ticket ownership

`About the team`:

- CorpSec Response operates 24/7 as a global, follow-the-sun team protecting Amazon's corporate infrastructure. We combine deep human expertise with leading autonomous investigation capabilities. Our engineers are hands-on investigators who also shape the AI systems that augment their work — creating a unique feedback loop between human security expertise and machine-scale automation.

`Inclusive Team Culture`:

- We are committed to building a diverse and inclusive team. Amazon's culture of inclusion is reinforced within our Leadership Principles, which remind team members to seek diverse perspectives, learn and be curious, and earn trust.

`Work-Life Balance`:

- We value sustainable performance. Our follow-the-sun model means you're not carrying a pager 24/7 — your node owns its shift, and clean handoffs are a core operational discipline.

`Growth and Impact`:

- This role offers a rare combination: hands-on technical security work at massive scale, leadership of a high-performing team, and direct influence over an AI-augmented security platform. You'll grow as both a security practitioner and a technical leader.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Bachelor's degree in computer science or equivalent, or experience in IT Security
- Experience in security operations, incident response, or security engineering
- Hands-on experience investigating security incidents (malware analysis, phishing response, credential compromise, or network intrusion)
- Proficiency in Python or similar scripting language for security automation and tooling
- Experience with log analysis platforms (Splunk, ELK, or equivalent) and EDR tools (CrowdStrike, Carbon Black, or equivalent)
- Knowledge of networking protocols (HTTP, DNS, TCP/IP) and operating system internals (Windows and Linux)

`加分要求 (Preferred)` — 原文加分區:

- Experience performing detection engineering in a dedicated or hybrid capacity supporting incident response and threat intelligence operations
- Experience designing or validating AI/LLM-powered automation in a security context
- Proficiency in at least one specialization domain: Malware Analysis / Reverse Engineering; Digital Forensics; Security Tool Development & Automation; Network & OS Security; Identity Management
- Experience with threat intelligence platforms and IOC enrichment (VirusTotal, MITRE ATT&CK framework)
- Experience writing detection rules (YARA, Sigma, or custom)
- Experience with Amazon Web Services and cloud security
- Track record of building security automation that measurably reduced manual operational burden
- Security certifications (GCIH, GCFA, GREM, OSCP, or equivalent) are a plus but not required

`Acknowledgement of country`:

- In the spirit of reconciliation Amazon acknowledges the Traditional Custodians of country throughout Australia and their connections to land, sea and community. We pay our respect to their elders past and present and extend that respect to all Aboriginal and Torres Strait Islander peoples today.

`IDE statement`:

- Amazon is an equal opportunity employer and does not discriminate on the basis of protected veteran status, disability, or other legally protected status.
- Our inclusive culture empowers Amazonians to deliver the best results for our customers. If you have a disability and need a workplace accommodation or adjustment during the application and hiring process, including support for the interview or onboarding process, please visit https://amazon.jobs/content/en/how-we-hire/accommodations for more information. If the country/region you’re applying in isn’t listed, please contact your Recruiting Partner.

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne, Australia. 原文: `- Experience performing detection engineering in a dedicated or hybrid capacity supporting incident response and threat intelligence operations`
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| LLM 應用 (RAG, 評測, 微調) | 技能 | 做一個含 RAG 與評測的專案 | 2-4 個月 |
| 工作流引擎 (Temporal 等) | 技能 | 做一個 Temporal PoC | 1-2 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 轉資安軌道; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 分散式系統與高流量 + 可靠度與事故處理`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); RAG, 向量搜尋, Agent 評測或模型訓練經驗; Temporal / DBOS 等工作流引擎經驗. 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
