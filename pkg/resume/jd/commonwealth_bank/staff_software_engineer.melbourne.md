---
company: "Commonwealth Bank"
title: "Staff Software Engineer"
department: null
role_type: staff_ic
role_facing: internal
domain: null
job_post_id: "13050835"
url: "https://builtin.com/job/staff-software-engineer/13050835"
source: builtin
posted: 2026-12-09
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 54
status: not_applied
status_updated: 2026-12-10
---
# Commonwealth Bank - Staff Software Engineer

[← 回到 Commonwealth Bank 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `54 / 100`
>
> `結論`: CommBank Staff Software Engineer (雲原生平台 AWS + Kubernetes), 原文核心是 EKS 平台擁有權, GitOps 與 AI / RAG 偏好, 履歷 Kubernetes 只有部署層. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `災備與資料遷移`: 跨資料中心災備框架 (binlog, RPO ≤1 分鐘, RTO 5 分鐘), 約 25 天線上零停機用戶級資料遷移.
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
>
> `不符合的部分`:
>
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `機器學習 / 模型訓練`: 履歷只有 GPU 推論排程 (TSMC), 沒有模型訓練或 ML 產品經驗.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
> - `LLM 應用 (RAG, 評測, 微調)`: 個人專案用過 MCP 與 Google GenAI ADK, 沒有 RAG, 向量搜尋或 Agent 評測的生產經驗.
> - `C# / .NET`: 履歷沒有 C# / .NET, 依規則在非硬性限制時按 80% 覆蓋.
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
| 公司 (Company) | Commonwealth Bank |
| 職稱 (Title) | Staff Software Engineer |
| 部門 (Department) | 未標示 |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `null` |
| 分軌 (Track) | `backend` |
| 職級 (Level) | Staff |
| 地點 (Location) | Melbourne, Victoria, Australia |
| 職缺編號 (Job Post ID) | `13050835` |
| 原始連結 (Original Link) | [Built In](https://builtin.com/job/staff-software-engineer/13050835) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-12-09 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

- Lead the design and operation of secure, resilient cloud-native platforms. - Shape an evolving enterprise platform while mentoring engineers and improving engineering practices. - Work with AWS, Kubernetes, Python and AI technologies as CommBank advances its technology strategy. Do Work That Matters As a Staff Software Engineer, you’ll provide hands-on technical leadership across cloud-native platforms and enterprise content services. Following the migration of OpenText products from on-premises infrastructure to AWS-hosted, containerised services, the team is focused on operating, strengthening and progressively enhancing the platform, inc...

## 崗位職責 (Responsibilities)

- Lead the design, development, deployment and operation of secure, scalable cloud-native software solutions
- Shape architecture and technical direction across AWS and Kubernetes-based platforms
- Develop software and automation
- Integrate AI-enabled capabilities into the platform and guide their practical, responsible adoption
- Embed comprehensive automated testing, observability, monitoring and secure-by-design engineering practices
- Improve delivery through infrastructure as code, continuous integration and deployment, GitOps and reusable engineering patterns
- Strengthen operational resilience, reliability, disaster recovery, performance and cost efficiency
- Mentor engineers, share knowledge and influence technical outcomes across squads and the wider crew.

`We’re interested in hearing from people who`:

- You’re an experienced software engineer and technical leader who enjoys working across software, platforms and operations. You can turn complex requirements into practical engineering solutions, influence architectural decisions and support others to grow. Experience applying AI within software or platform engineering is strongly preferred, although candidates with relevant exposure and a strong ability to build capability will also be considered.

`You’ll bring`:

- Strong software engineering experience in Python, Java or .NET, including sound design, testing and secure coding practices.
- Deep hands-on experience designing and operating solutions on AWS and Kubernetes, ideally including Amazon EKS.
- Practical experience with AI-enabled solutions, intelligent automation, machine learning integration patterns, retrieval-augmented generation or agentic AI.
- Experience with continuous integration and deployment, GitHub Actions, GitOps, Argo CD, Helm and infrastructure as code such as CloudFormation.
- Strong knowledge of observability, reliability engineering, security, identity and access management, encryption and operational support.
- The ability to provide technical leadership, mentor engineers and influence architecture and engineering standards across teams.
- Experience with relational or NoSQL databases, such as PostgreSQL, Oracle or MongoDB, will be well regarded.

`Working with us`:

- At CommBank, we're committed to creating an accessible, inclusive and respectful workplace. If you require support or adjustments, please let us know. We welcome applications from people of all backgrounds, and we're particularly committed to making a positive difference for Aboriginal and/or Torres Strait Islander Peoples. For support, please contact 1800 989 696.
- If this sounds like your next opportunity, apply now.
- If you're already part of the Commonwealth Bank Group (including Bankwest, x15ventures), you'll need to apply through Sidekick to submit a valid application. We’re keen to support you with the next step in your career.
- We're aware of some accessibility issues on this site, particularly for screen reader users. We want to make finding your dream job as easy as possible, so if you require additional support please contact HR Direct on 1800 989 696.

`Advertising End Date: 22/12/2026`:


`Read Full Description`:


## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Strong software engineering experience in Python, Java, or .NET, including design, testing, and secure coding practices
- Deep hands-on experience designing and operating solutions on AWS and Kubernetes, ideally Amazon EKS
- Experience with AI-enabled solutions, intelligent automation, machine learning integration patterns, retrieval-augmented generation, or agentic AI
- Experience with continuous integration and deployment, GitHub Actions, GitOps, Argo CD, Helm, and infrastructure as code such as CloudFormation
- Strong knowledge of observability, reliability engineering, security, identity and access management, encryption, and operational support
- Ability to provide technical leadership, mentor engineers, and influence architecture and engineering standards across teams
- Experience with relational or NoSQL databases such as PostgreSQL, Oracle, or MongoDB

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne, Victoria, Australia.
- 2026-12-10 由 Built In 職缺頁 (原頁為第三方彙整, 官方連結待核對) 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| 機器學習 / 模型訓練 | 技能 | 補 ML 工程專案與模型服務 | 6-12 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |
| LLM 應用 (RAG, 評測, 微調) | 技能 | 做一個含 RAG 與評測的專案 | 2-4 個月 |
| C# / .NET | 技能 | 補 C# 專案 | 2-3 個月 |

`缺了會怎樣`: 後端工程職缺, 主軸與履歷的 Go / Java 後端, 高流量與分散式系統同向. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 維持 Go / Java 後端主線, 補該公司領域知識; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 分散式系統與高流量 + 可靠度與事故處理`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試); RAG, 向量搜尋, Agent 評測或模型訓練經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
