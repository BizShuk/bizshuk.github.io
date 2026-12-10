---
company: "Binance"
title: "Senior Infrastructure Security Engineer(DevSecOps) - APAC Remote"
department: "Infra Service"
role_type: ic
role_facing: internal
domain: crypto
job_post_id: "5041041101"
url: "https://job-boards.eu.greenhouse.io/binance/jobs/5041041101"
source: greenhouse
posted: 2026-11-19
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 44
status: not_applied
status_updated: 2026-12-10
---
# Binance - Senior Infrastructure Security Engineer(DevSecOps) - APAC Remote

[← 回到 Binance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `44 / 100`
>
> `結論`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 結構性缺口大, 見缺口分析, 不建議投.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `Go`: Go 是近年主力語言 (ByteDance Kitex / gRPC 微服務).
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
>
> `不符合的部分`:
>
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `LLM 應用 (RAG, 評測, 微調)`: 個人專案用過 MCP 與 Google GenAI ADK, 沒有 RAG, 向量搜尋或 Agent 評測的生產經驗.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `- Remote-first, work-from-home arrangement (may vary depending on the nature of the role and team)`
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Binance |
| 職稱 (Title) | Senior Infrastructure Security Engineer(DevSecOps) - APAC Remote |
| 部門 (Department) | Infra Service |
| 角色類型 (Role Type) | `ic` · `internal` · `crypto` |
| 分軌 (Track) | `security` |
| 職級 (Level) | Senior |
| 地點 (Location) | Australia; Hong Kong; Malaysia; New Zealand; Singapore; Taiwan |
| 職缺編號 (Job Post ID) | `5041041101` |
| 原始連結 (Original Link) | [Greenhouse](https://job-boards.eu.greenhouse.io/binance/jobs/5041041101) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-11-19 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Binance is a leading global blockchain ecosystem behind the world’s largest cryptocurrency exchange by trading volume and registered users. We are trusted by 300+ million people in 100+ countries for our industry-leading security, user fund transparency, trading engine speed, deep liquidity, and an unmatched portfolio of digital-asset products. Binance offerings range from trading and finance to education, research, payments, institutional services, and more. Our mission is to increase the freedom of money and financial access for people around the world.

## 崗位職責 (Responsibilities)

- We are looking for an experienced Infrastructure Security Engineer with strong expertise in securing Linux systems, cloud infrastructure, and containerized environments.
- The ideal candidate should have deep hands-on experience in Linux system security, vulnerability management, cloud security architecture, and infrastructure security engineering. This includes system hardening and patch management, kernel and core package vulnerability assessment, system behavior monitoring, security logging and telemetry, application execution control (allowlisting), and container security.
- You will be responsible for designing and building scalable security solutions to strengthen Binance's infrastructure security posture. In addition, you will work on emerging security challenges associated with AI applications and AI agents, leveraging automation and AI LLM-based technologies to improve security detection, analysis, and response capabilities.
- Design, implement, and continuously improve security controls and solutions to protect Binance's infrastructure across cloud and on-premises environments.
- Develop and maintain security infrastructure and platforms, including Bastion Hosts, CVE Detection and Management Systems, Infrastructure Security Monitoring, and Alerting Systems.
- Build automated vulnerability detection, assessment, prioritization, and remediation workflows covering operating systems, kernels, core packages, containers, and cloud infrastructure.
- Leverage system telemetry, audit logs, network traffic, and security analytics to identify suspicious activities, potential compromises, and infrastructure-level threats.
- Conduct infrastructure-level penetration testing, security assessments, and attack simulations to identify security weaknesses and drive remediation.
- Implement security controls for cloud infrastructure and containerized environments, including IAM, network segmentation, secrets management, workload isolation, and runtime protection.
- Develop security solutions to protect internal AI applications, AI agents, and supporting infrastructure against threats such as prompt injection, tool misuse, privilege escalation, and sensitive data exfiltration.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Deep expertise in GNU/Linux systems, including system hardening, patch management, process and behavior monitoring.
- Practical software development experience in Python, Go, or JavaScript.
- Strong hands-on experience with AWS or other major cloud platforms, including cloud security architecture and related security service such as IAM, AWS GuardDuty, AWS Config, CloudTrail.
- Hands-on experience with Docker and Kubernetes security, including container isolation, runtime protection, image security, and Kubernetes RBAC.
- Solid understanding of vulnerability management, privilege escalation, access control, endpoint security, system auditing, and infrastructure attack and defense techniques.
- Familiarity with security technologies and practices such as secrets management, workload identity, network segmentation, and runtime threat detection.
- Relevant hands-on experience in using LLMs and coding agents in your projects, and have applied them to at least one security task (e.g., code review, recon, or analyzing a vulnerability).

`加分要求 (Preferred)` — 原文加分區:

- Experience with endpoint detection and response (EDR), application allowlisting, file integrity monitoring, and host-based intrusion detection.
- Experience with Linux security technologies such as eBPF, Linux Audit Framework, SELinux, AppArmor, seccomp, and kernel security mechanisms.
- Good understanding of LLM-based applications and AI agent architectures, including prompt engineering, prompt injection, tool-calling security, and AI application security. Practical experience in securing LLM applications or AI agents.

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
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| LLM 應用 (RAG, 評測, 微調) | 技能 | 做一個含 RAG 與評測的專案 | 2-4 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 轉資安軌道; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 不值得轉向, 分數低且軌道不同.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + Go + 分散式系統與高流量`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); RAG, 向量搜尋, Agent 評測或模型訓練經驗; C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
