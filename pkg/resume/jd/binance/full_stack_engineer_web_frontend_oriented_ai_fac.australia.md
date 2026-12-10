---
company: "Binance"
title: "Full Stack Engineer (Web,Frontend Oriented) — AI Facial Recognition, Identity & Security (Fully Remote)"
department: "Experience & Connectivity Service"
role_type: ic
role_facing: internal
domain: crypto
job_post_id: "5007086101"
url: "https://job-boards.eu.greenhouse.io/binance/jobs/5007086101"
source: greenhouse
posted: 2026-10-18
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 8
education: bachelor_cs
score: 44
status: not_applied
status_updated: 2026-12-10
---
# Binance - Full Stack Engineer (Web,Frontend Oriented) — AI Facial Recognition, Identity & Security (Fully Remote)

[← 回到 Binance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `44 / 100`
>
> `結論`: 前端 / 全端工程職缺, 履歷近年沒有現代前端生產經驗 (前端是 Change Healthcare 時期的 JavaScript / React). 結構性缺口大, 見缺口分析, 不建議投.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `微服務與 API`: Go 微服務 (Kitex / gRPC), 微服務拆分與治理, Java Spring 服務.
> - `部署工具鏈 (deploy-only)`: Docker, Kubernetes (Istio), Terraform, Argo CD GitOps 用於部署與 CI/CD, 不是平台擁有者.
> - `壓測與容量規劃`: 2x 單資料中心負載測試, 在資源受限下擴容約 50%.
>
> `不符合的部分`:
>
> - `網路工程 (BGP, 光網路, 交換)`: 履歷沒有網路設備, 路由協定或光傳輸經驗.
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
| 職稱 (Title) | Full Stack Engineer (Web,Frontend Oriented) — AI Facial Recognition, Identity & Security (Fully Remote) |
| 部門 (Department) | Experience & Connectivity Service |
| 角色類型 (Role Type) | `ic` · `internal` · `crypto` |
| 分軌 (Track) | `frontend` |
| 職級 (Level) | Mid |
| 地點 (Location) | Australia; Hong Kong; New Zealand; Singapore; Taiwan; United Arab Emirates |
| 職缺編號 (Job Post ID) | `5007086101` |
| 原始連結 (Original Link) | [Greenhouse](https://job-boards.eu.greenhouse.io/binance/jobs/5007086101) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 8+ 年 (原文) |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-10-18 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Binance is a leading global blockchain ecosystem behind the world’s largest cryptocurrency exchange by trading volume and registered users. We are trusted by 300+ million people in 100+ countries for our industry-leading security, user fund transparency, trading engine speed, deep liquidity, and an unmatched portfolio of digital-asset products. Binance offerings range from trading and finance to education, research, payments, institutional services, and more. Our mission is to increase the freedom of money and financial access for people around the world. About the Team The Identity & Security team owns the front door to Binance. We build and...

## 崗位職責 (Responsibilities)

- Build the in-house AI facial recognition security product end to end — KYC verification, liveness detection, face matching — replacing the existing third-party vendor solution
- Build authentication capabilities end to end: passkeys / FIDO2 (WebAuthn), authenticator apps, security keys, SMS and email verification, and biometric flows
- Own the multi-factor authentication orchestration layer — verification strategy, step-up logic, and user-level customization — balancing security strength against completion rate with measurable outcomes
- Collaborate closely with the AI algorithm team to integrate facial recognition, liveness detection, and other AI model capabilities into the product frontend and backend, building high-concurrency, low-latency online inference services
- Maintain and evolve the shared security component and logic libraries consumed by multiple product applications, and the authentication SDKs published to teams across the company; take responsibility for bundle size, initialization behavior, and backward compatibility
- Develop and operate the Node.js server-side layer: server-side rendering, route-level authentication guards, session validation and redirects, localized routing, and first-paint performance
- Build and refine the BFF layer — aggregating upstream security services and turning raw error codes into results the frontend can consume and users can act on
- Use funnel and event data to find drop-off in login and verification flows, and drive optimization from evidence rather than intuition
- Collaborate closely with product, design, risk, customer support, backend, iOS, and Android teams; independently own the end-to-end design and delivery of a sub-domain such as passkeys, MFA orchestration, or facial recognition verification

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Bachelor's or Master's degree in Computer Science, Engineering, or equivalent industry experience
- 3–8 years of frontend or full stack engineering experience, including consumer-facing products taken from zero to one or evolved over multiple years
- Strong web fundamentals: HTML, CSS, React, JavaScript/TypeScript, browser rendering, networking, caching, and performance optimization
- Production Node.js experience: server-side rendering or isomorphic applications, BFF layering, API aggregation and caching, and the ability to independently debug server-side runtime issues
- A clear methodology for modeling complex flows — authentication and verification are highly branched, stateful, interruptible, and resumable, and need to be abstracted into testable, reusable models rather than nested conditionals
- Solid engineering practice: modular architecture, component design, unit and E2E testing, CI/CD, and responsible judgment on breaking changes to shared libraries (versioning, staged rollout, rollback)
- Proficient with AI-assisted development tools (Cursor / Claude Code / Copilot, etc.) with practical experience incorporating them into daily development workflows
- Fluency in Mandarin is required to be able to coordinate with overseas partners and stakeholders. Additional languages would be an advantage.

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

- 地點 / 出勤: Australia; Hong Kong; New Zealand; Singapore; Taiwan; United Arab Emirates. 原文: `- Remote-first, work-from-home arrangement (may vary depending on the nature of the role and team)`
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 網路工程 (BGP, 光網路, 交換) | 領域 | 網路基礎課與實驗環境 | 6-12 個月 |

`缺了會怎樣`: 前端 / 全端工程職缺, 履歷近年沒有現代前端生產經驗 (前端是 Change Healthcare 時期的 JavaScript / React). 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 TypeScript / React 專案; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 不值得轉向, 分數低且軌道不同.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 分散式系統與高流量 + 微服務與 API`. 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
