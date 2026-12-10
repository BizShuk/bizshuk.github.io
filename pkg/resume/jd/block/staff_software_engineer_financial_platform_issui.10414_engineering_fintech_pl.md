---
company: "Block"
title: "Staff Software Engineer, Financial Platform - Issuing"
department: "10414 Engineering - Fintech Platform"
role_type: staff_ic
role_facing: internal
domain: payments
job_post_id: "5414628008"
url: "http://block.xyz/careers/jobs/5414628008?gh_jid=5414628008"
source: greenhouse
posted: 2026-09-10
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 12
education: bachelor_cs
score: 62
status: not_applied
status_updated: 2026-12-10
---
# Block - Staff Software Engineer, Financial Platform - Issuing

[← 回到 Block 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `62 / 100`
>
> `結論`: Block Financial Platform - Issuing Staff (Kotlin / Java 類), 領域缺口同 Senior 版 (卡片發行), 再加 Staff 的跨團隊技術方向範圍. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
> - `AI 輔助開發`: 日常 AI-native 開發, 自寫 Agent SDK (MCP, Google GenAI ADK 後端); 不含 RAG, 向量搜尋, 評測.
>
> `不符合的部分`:
>
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `發卡 / 卡組織 (card issuing)`: 履歷沒有卡片發行, 卡組織或 EMV 經驗, 錢包與對帳只是相鄰.
> - `清算 / 結算 / 支付軌道`: 履歷沒有清算, 結算系統實作或澳洲支付軌道 (NPP, BECS) 經驗.
> - `帳本 / 會計 / 核心銀行`: 履歷沒有帳本設計, 會計或核心銀行經驗, 只有錢包資料層與對帳.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 原文簽證 / 工作權相關敘述 (原文): `- Deep, current expertise with at least one major card network, ideally Visa, including direct connectivity, ISO 8583, authorization and clearing flows, stand-in processing, specifications, certification, and mandate cyc...`
> - 出勤安排 (原文): `Every benefit we offer is designed with one goal: empowering you to do the best work of your career while building the life you want. Remote work, medical insurance, flexible time...`
> - 刊登日 2026-09-10 已超過 60 天, 但官方頁面抓取當日 (2026-12-10) 仍列出; 投遞前要確認仍開放.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Block |
| 職稱 (Title) | Staff Software Engineer, Financial Platform - Issuing |
| 部門 (Department) | 10414 Engineering - Fintech Platform |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `payments` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Staff |
| 地點 (Location) | Melbourne, Australia |
| 職缺編號 (Job Post ID) | `5414628008` |
| 原始連結 (Original Link) | [Greenhouse](http://block.xyz/careers/jobs/5414628008?gh_jid=5414628008) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 12+ 年 (原文) |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-09-10 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

It all started with an idea at Block in 2013. Initially built to take the pain out of peer-to-peer payments, Cash App has gone from a simple product with a single purpose to a dynamic ecosystem, developing unique financial products, including Afterpay/Clearpay, to provide a better way to send, spend, invest, borrow and save to our 50+ million monthly active customers. We want to redefine the world’s relationship with money to make it more relatable, instantly available, and universally accessible. Today, Cash App has thousands of employees working globally across office and remote locations, with a culture geared toward innovation, collaborat...

## 崗位職責 (Responsibilities)

- At Block, we strive to build the best financial products in the world. The Financial Platform Issuing team owns the card issuing platform that serves every Block brand — powering Cash App Card, the fourth-largest debit card program in the US, alongside Square Card and the new card programs Block launches next.
- We run the full lifecycle of a card: issuance, fulfillment, and activation; real-time transaction authorization and processing across card networks; digital wallet provisioning; 3-D Secure authentication; clearing and settlement; and disputes. When a customer taps their card at a register, our systems decide the outcome in milliseconds, around the clock, in partnership with card networks and bank partners.
- As a Staff Software Engineer on the Issuing server engineering team, you will bring deep card-network expertise to some of the most complex technical work on our roadmap. You will work alongside technical leads and cross functional teams, going deep where our platform meets the networks: specifications, protocols, certification, mandates, conformance, and production behavior.
- This is a hands-on role. You will build systems and tooling, debug at the message level, and turn your network expertise into durable capabilities that other engineers can use. You will also work directly with the networks themselves — not only understanding what they require, but knowing where and how to influence outcomes for Block.
- Be a deep technical expert on global card networks, helping Issuing teams interpret network specifications, message flows, certification requirements, mandates, and production behavior — and working directly with the networks to influence requirements, resolve ambiguity, and secure outcomes that matter for Block.
- Lead complex, ambiguous engineering problems at the network boundary that span multiple teams, systems, or domains.
- Partner with technical leads, program DRIs, and senior stakeholders to shape solutions where card-network requirements intersect with Block's issuing platform.
- Stay deeply hands-on: write production code, build certification and conformance tooling, analyze network messages, review designs and code, and debug issues down to the protocol and field level.
- Drive network certification and mandatory release cycles end to end, and translate network requirements into clear, pragmatic engineering decisions.
- Establish shared frameworks, standards, tooling, and practices that make network expertise durable and enable teams to operate independently.
- Raise the technical capability of engineers around you through design guidance, code reviews, mentorship, documentation, and clear technical judgment.
- Apply AI-powered tools throughout the engineering lifecycle to improve velocity and quality, and help establish effective patterns for broader team use.
- Share operational ownership of critical financial systems through on-call, incident response, and continuous improvements to reliability and correctness.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- A minimum of 12 years of related experience with a Bachelor’s degree; or 8 years and a Master’s degree; or a PhD with 5 years experience; or equivalent experience.
- Deep, current expertise with at least one major card network, ideally Visa, including direct connectivity, ISO 8583, authorization and clearing flows, stand-in processing, specifications, certification, and mandate cycles.
- Personally built, certified, or operated a live direct network connection — not only integrated through a processor.
- Experience working directly with card networks to land concrete outcomes, such as rulings, exceptions, extensions, configuration changes, defect fixes, or certification outcomes.
- Strong hands-on software engineering experience building and operating highly reliable financial or payments systems at scale.
- A track record of leading technically complex, ambiguous work across team boundaries and influencing technical direction beyond your immediate area of ownership.
- Experience creating durable technical leverage — frameworks, standards, tooling, architecture, or practices that other engineers and teams adopt.
- Broad understanding of the card lifecycle, with depth in areas such as issuance and fulfillment, provisioning and activation, authorization, ledgering, clearing and settlement, reconciliation, disputes, or fraud.
- Working knowledge of Mastercard and American Express, alongside deep expertise in at least one major network.
- Fluency with AI-assisted engineering workflows and sound judgment in evaluating and applying AI-generated output.
- Willingness to participate in an on-call rotation for critical financial systems.
- We’re working to build a more inclusive economy where our customers have equal access to opportunity, and we strive to live by these same values in building our workplace. Block is a proud equal opportunity employer. We work hard to evaluate all employees and job applicants consistently, without regard to identity or other legally protected class.
- We believe in being fair, and are committed to an inclusive interview experience, including providing reasonable accommodations to disabled applicants throughout the recruitment process. We encourage applicants to share any needed accommodations with their recruiter, who will treat these requests as confidentially as possible. Want to learn more about what we’re doing to build a workplace that is fair and square? Check out our I+D page.
- Block is a globally distributed company and this role will require working with other employees in multiple time zones. You may be required to perform work outside of normal business as part of this role

`Application Guidelines`:

- Candidates may submit up to 9 active applications within a 60-day period. Reapplications to the same role are accepted 90 days after a previous application has been reviewed.

`Use of AI in Our Hiring Process`:

- We may use automated AI tools to evaluate job applications for efficiency and consistency. These tools comply with local regulations, including bias audits, and we handle all personal data in accordance with state and local privacy laws.
- Contact us here with hiring practice or data usage questions.
- Every benefit we offer is designed with one goal: empowering you to do the best work of your career while building the life you want. Remote work, medical insurance, flexible time off, retirement savings plans, and modern family planning are just some of our offering. Check out our other benefits at Block.
- Block, Inc. (NYSE: XYZ) builds technology to increase access to the global economy. Each of our brands unlocks different aspects of the economy for more people. Square makes commerce and financial services accessible to sellers. Cash App is the easy way to spend, send, and store money. Afterpay is transforming the way customers manage their spending over time. TIDAL is a music platform that empowers artists to thrive as entrepreneurs. Bitkey is a simple self-custody wallet built for bitcoin. Proto is a suite of bitcoin mining products and services. Together, we’re helping build a financial system that is open to everyone.

`其他條件 (Other)`:

- 地點 / 出勤: Melbourne, Australia. 原文: `Every benefit we offer is designed with one goal: empowering you to do the best work of your career while building the life you want. Remote work, medical insurance, flexible time...`
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| 發卡 / 卡組織 (card issuing) | 領域 | 讀卡組織規則與發卡流程 | 6-12 個月 |
| 清算 / 結算 / 支付軌道 | 領域 | 讀 NPP / ISO 20022 與清算流程 | 3-6 個月 |
| 帳本 / 會計 / 核心銀行 | 領域 | 讀雙分錄帳本設計並做 PoC | 3-6 個月 |

`缺了會怎樣`: 可靠度 / 平台類職缺, 對上履歷的 99.99% SLO, on-call, 容量規劃與災備; Kubernetes 與 Terraform 只有部署層經驗, 不是平台擁有者. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 Kubernetes 平台擁有者經驗; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 可靠度與事故處理 + 技術領導與標準`. 不可主張: 卡片發行 / 卡組織經驗; 清算, 結算系統或澳洲支付軌道經驗; 帳本設計, 會計或核心銀行經驗; C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
