---
company: "Immutable"
title: "Senior Product Security Engineer"
department: "Platform | Security & IT"
role_type: ic
role_facing: internal
domain: crypto
job_post_id: "80353766-d815-497e-bf5f-17594677fcd9"
url: "https://jobs.lever.co/immutable/80353766-d815-497e-bf5f-17594677fcd9"
source: direct
posted: null
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 50
status: not_applied
status_updated: 2026-12-10
---
# Immutable - Senior Product Security Engineer

[← 回到 Immutable 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `50 / 100`
>
> `結論`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
> - `AI 輔助開發`: 日常 AI-native 開發, 自寫 Agent SDK (MCP, Google GenAI ADK 後端); 不含 RAG, 向量搜尋, 評測.
>
> `不符合的部分`:
>
> - `GCP`: 履歷沒有 GCP 使用或認證, 只有 AWS Solutions Architect Associate.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `🌟 Our flexible working model blends the best of both worlds: Sydney-based employees enjoy hybrid 3 days a week in our vibrant head office, while remote team members can work from h...`
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Immutable |
| 職稱 (Title) | Senior Product Security Engineer |
| 部門 (Department) | Platform / Security & IT |
| 角色類型 (Role Type) | `ic` · `internal` · `crypto` |
| 分軌 (Track) | `security` |
| 職級 (Level) | Senior |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `80353766-d815-497e-bf5f-17594677fcd9` |
| 原始連結 (Original Link) | [官方職缺頁](https://jobs.lever.co/immutable/80353766-d815-497e-bf5f-17594677fcd9) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 未標示 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

原文未另分節描述團隊.

## 崗位職責 (Responsibilities)

`原頁沒有明確分節, 以下為原文全文 (已移除公司福利與平等機會等範本段落)`:


`About Us 🚀`:

- Immutable is the world's fastest-growing game platform, built to power the next generation of games. Immutable's full-stack product suite powers every stage of game creation and growth from infrastructure to player engagement.
- Founded in 2018, we're one of the fastest Australian companies to reach unicorn status, raising more than AUD $400M+ at a valuation of AUD $3.5B. Today more than 700 games build on Immutable, and industry leaders like Ubisoft have chosen us as their partner for the future of gaming. Immutable Audience, our newest product line, is the fastest-growing SaaS in our history.
- We're growing faster than we ever have, and we're hiring the talent who'll take it further 🚀

`About The Role 🤔`:

- Immutable builds products for game studios. One side of the business is Immutable Audience, our AI-native growth platform for games, It captures, identifies, and activates audiences across every stage of a game's launch, from anonymous web traffic, through Steam wishlist, through purchase, through retention. The platform is used by over 800 games launching on Steam, console, and cross-platform. The other is blockchain infrastructure, including our own Ethereum layer-2 network and Passport, a wallet players use to hold real digital assets. For a security engineer, this means a wide spread of work across web apps and APIs, AWS and GCP, and smart contracts where a bug has a dollar value attached.
- You’ll join a security team of five and report to our Head of Security. Most of your time will be spent with the product engineering teams, reviewing new services, building threat models with them and fixing issues in their code. Our target is to fix 80% of vulnerabilities before they reach production, and this role is central to hitting it.

`You'll Be Empowered To 🎮`:

- Own, our vulnerability management program, including the Bugcrowd and Immunefi bug bounties and findings from our scanning tools, with a goal of 90%+ SLA compliance on critical and high issues
- Own the AI agents that review pull requests for security issues and triage incoming bugs
- A security context layer (threat models, asset inventory, past findings) that lets those agents triage and propose fixes with less human input
- Keeping our threat models and attack graphs current as the product changes

`We'd Love You To Bring 🤝`:

- Application security depth. You can find a broken auth flow or an injection bug in code, explain why it happened and fix it properly. You’re also a capable software engineer who ships production code, whether that’s a fix in someone else’s service or a tool you built from scratch.
- You’ve built AI tooling yourself. It might be an agent, an automation or an internal tool, and you can tell us what worked, what didn’t and how you knew. Plenty of people use AI tools well. For this role we need someone who builds them.
- Solid AWS security experience will help a lot (IAM, network controls, secrets, misconfigurations). GCP, detection and response experience, and web3 knowledge are all useful, though none are deal-breakers. Side projects and open source work tell us a lot, so please include them.
- You’ll enjoy this if you like autonomy, work well beside engineers and are happy to help out in other parts of security when a small team needs it. It’s probably not a fit if you’d rather report findings than fix them.

`Bonus Points For ✅`:

- Web3 experience, such as wallet, smart contract or dApp security. You can learn it here, but it’ll help from day one.
- Deeper detection and response experience, or a real interest in growing into it
- Experience running a bug bounty program or findings pipeline end to end
- We are proud of the benefits that we offer for all of our employees globally.

`Here is a snapshot 😊`:


`Attracting the best global talent`:

- 💸 We commit to paying globally competitive base salaries and contributions to a long-term fund
- 📊 Sharing our products' success through Employee Stock Options ESOP
- 🌟 Our flexible working model blends the best of both worlds: Sydney-based employees enjoy hybrid 3 days a week in our vibrant head office, while remote team members can work from home or utilise access to global office hubs via a WeWork All-Access pass
- 🥘 Lunch is ordered fresh every day in our friendly office in Sydney CBD

`🎉 Quarterly End of Cycle Celebration Awards`:

- 💻 USD $500 WFH allowance to set up your home office
- ☎️ USD $600 per annum to put toward your internet and phone usage.
- 🥳 USD $75 per quarter for remote employees to celebrate with local team members
- ⛑️ We also support our US Employees with Medical and 401K Insurance
- 🚘 Our Australian Employees can access Novated Leasing and save money by paying fort their car using pre & post-tax dollars

`Levelling up your growth`:

- 🌱 We offer up to USD $1,350 per annum for classes, courses, AI tooling or events to support your growth and development

`📚 Enjoy access to free online courses via Udemy`:


`Helping you thrive`:

- 💆🏽‍♀️ Enjoy USD $800 per year to put toward your health and wellbeing
- 🤗 Get 24/7 access to unlimited counselling for you and your family when you need it through our EAP Service
- 🎁 Monthly subsidy and discounted rate with ClassPass, including a 1-year free membership to Breethe

`Leave when you need it the most`:


`👨‍👧‍👦 Paid parental leave`:

- 🌟 Enjoy 2 additional paid annual leave days at the end of the year

`🎂 Enjoy a paid day off on your birthday`:


`Additional Information`:

- Immutable is committed to building and fostering an inclusive, diverse workplace. We believe in incorporating everyone's perspectives and experiences as this has been a significant driver of our success so far.
- We are a 2026 Circle Back Initiative Employer. This means a human reviews every application and we commit to responding to every applicant.
- A note to recruitment agencies: Our internal team has this role covered, so there is no need to reach out - We don't accept unsolicited agency resumes and are not responsible for any fees related to unsolicited resumes. Thank you!

`Join us in shaping the future of gaming!`:

- We may use artificial intelligence (AI) tools to support parts of the hiring process, such as reviewing applications, analyzing resumes, or assessing responses and identifying potential inconsistencies or verification signals in application materials based on available information. These tools assist our recruitment team but do not replace human judgment. Final hiring decisions are ultimately made by humans. If you would like more information about how your data is processed, please contact us

## 任職要求 (Requirements)

`硬性要求 (Must-have)` 與 `加分要求 (Preferred)`: 見上方崗位職責區的原文全文, 原頁沒有拆分.

`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia. 原文: `🌟 Our flexible working model blends the best of both worlds: Sydney-based employees enjoy hybrid 3 days a week in our vibrant head office, while remote team members can work from h...`
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| GCP | 技能 | 做一個 GCP 上的小專案並考 ACE / Professional | 2-3 個月 |

`缺了會怎樣`: 資安工程職缺, 履歷沒有資安本業 (只有應用層的 JWT, KMS, Fortify 修復). 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 轉資安軌道; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 可靠度與事故處理 + 微服務與 API`. 不可主張: GCP 經驗或認證. 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
