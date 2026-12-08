---
company: "OKX"
title: "Staff/Senior Java Engineer, OKX Web3 Wallet"
department: "Engineering"
role_type: ic
role_facing: internal
domain: crypto
job_post_id: "7821268003"
url: "https://job-boards.greenhouse.io/okx/jobs/7821268003"
source: greenhouse
posted: 2026-07-30
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 5
education: null
score: 80
status: not_applied
status_updated: 2026-12-07
---
# OKX - Staff/Senior Java Engineer, OKX Web3 Wallet

[← 回到 OKX 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `80 / 100`
>
> `結論`: OKX Wallet (Web3 自託管錢包) 的 Java 後端. 冪等, 重試, 補償, 高併發與生產排錯都對得上錢包資料層. 缺口是區塊鏈與私鑰簽章安全, 以及 Java 約 4.5 年對上約 5-10 年 Java 的描述.
>
> `符合的部分`:
>
> - 年資: JD 提到 `10` 年級距, 履歷 12+ 年軟體工程, 碩士 CS.
> - Java: Change Healthcare 約 4.5 年 (Spring Boot / MVC / Batch / Data).
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 錢包與交易一致性: ByteDance 錢包資料層的對帳, 交易一致性與跨資料中心交易資料備援; 另有清算結算服務重試造成鎖競爭事故的排查.
> - 訊息系統: Kafka, RocketMQ / RabbitMQ, AWS SQS / SNS.
> - 微服務: 微服務治理, gRPC 與 Kitex, 共用框架.
>
> `不符合的部分`:
>
> - Blockchain 或 wallet 經驗那條: 錢包是法幣錢包資料層, 不是鏈上錢包, EVM / Tron / Solana 沒有經驗.
> - 私鑰, 簽章, 重放保護等資產安全: 履歷沒有.
> - 約 5-10 年 Java: Java 約 4.5 年 (2017-2021), 近年主語言是 Go.
>
> `風險與紅旗`:
>
> - OKX 多數職缺同時掛香港與新加坡, 部分職缺寫明優先有香港工作權者, 要先確認新加坡受聘實體.
> - 加密交易所的監管環境變動快, 職缺可能突然關閉.
>
> `投遞前必問`:
>
> - 新加坡受聘實體與工作權要求, 是否優先香港.
> - 實際職級 (Senior 或 Staff) 與薪帶.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | OKX |
| 職稱 (Title) | Staff/Senior Java Engineer, OKX Web3 Wallet |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `ic` · `internal` · `crypto` |
| 分軌 (Track) | `business` (產品與應用開發) |
| 職級 (Level) | Senior / Staff |
| 地點 (Location) | 新加坡 (官方地點: Hong Kong, Hong Kong SAR; Singapore, Singapore) |
| 職缺編號 (Job Post ID) | `7821268003` |
| 原始連結 (Original Link) | [官方頁](https://job-boards.greenhouse.io/okx/jobs/7821268003) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 5 年 |
| 學歷要求 (Min Qualification) | 未明示 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-07-30 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

原文摘要: OKX Wallet is OKX's self-custody wallet, built for users worldwide to securely and conveniently store, manage, and use their on-chain assets. The wallet backend operates in a multi-chain, multi-asset, high-concurrency environment shaped by on-chain state uncertainty and strict fund-security requirements — combining the complex-systems challenges of traditional internet backends with the transactio

## 崗位職責 (Responsibilities)

原文:

- Own core wallet backend modules. Build and continuously improve address management, asset synchronization, transaction construction, broadcasting, on-chain confirmation, gas estimation, nonce management, and transaction-state tracking. Understand each module's role in the full wallet flow, and keep stability, performance, and maintainability front of mind. For complex requirements, break the problem down before choosing an implementation rather than stacking code or reusing old designs.
- Build transaction and on-chain interaction scenarios. Work on transfers, token approvals, contract interactions, cross-chain, swaps, DApp connections, and signature-request handling. Understand a transaction's full lifecycle — from initiation through construction, signing, broadcasting, on-chain confirmation, and final state update — and diagnose issues like stuck transactions, duplicate submissions, state inconsistencies, and on-chain success that isn't reflected in the business system, using logs, on-chain data, and call traces.
- Support multi-chain and new-chain integration. We already support EVM, Tron, and Solana, and continuously onboard new public chains, Layer 2 networks, and asset standards. Contribute to technical research, integration design, and feature development, accounting for differences in address models, account systems, transaction structures, signing methods, fees, and confirmation mechanisms — as well as node stability, asset sync, exception compensation, monitoring, and security boundaries.
- Ensure stable operation. Contribute to day-to-day stability work — monitoring, alerting, rate limiting, graceful degradation, retries, compensation, data reconciliation, and troubleshooting. When incidents occur, help investigate, narrow scope, and fix root causes; for recurring issues, drive systemic fixes such as added monitoring, stronger fallbacks, or design improvements.
- Drive your projects to delivery. Take ownership of the modules and projects you're responsible for. On work spanning product, QA, frontend, infrastructure, or other backend teams, proactively sync information, surface dependencies and risks, and drive issues to resolution. When requirements are unclear or opinions diverge, lay out the context, offer your own judgment, and help build consensus.
- Continuously raise engineering quality. Participate in design discussions, code reviews, and system optimization. Spot unreasonable designs, duplicated logic, and latent risks, and propose actionable improvements. Document technical decisions, post-incident learnings, and best practices, and help less-experienced teammates.
- Apply AI in daily development. Use AI coding tools (Claude Code, Cursor, Codex, etc.) to assist with code comprehension, scaffolding, unit tests, code review, troubleshooting, refactoring, and documentation — validating AI output for correctness, project conventions, performance, and security rather than using it unchecked.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Solid Java backend fundamentals. ~5–10 years of Java backend experience with a strong grasp of collections, concurrency, thread pools, the JVM, network communication, and common performance issues. Proficient with Spring Boot, Spring Cloud, MyBatis, or comparable stacks, able to independently design and build medium-to-large backend modules and reason about the mechanics behind the frameworks you use.
- Strong system design ability. Experience with complex or high-concurrency systems; comfortable with idempotency, retries, compensation, caching, message queues, distributed locks, data consistency, rate limiting, and service degradation. Able to own module- or service-level design and clearly explain the core flow, failure scenarios, and key trade-offs.
- Cognitive ability and judgment. Able to understand context and goals on ambiguous problems, separate symptom from root cause, and choose a fitting solution based on business value, user experience, stability, cost, and security — rather than reflexively adding complexity.
- Drive and ownership. Able to independently own a module or project end to end, from design through development, testing, and launch. Proactively communicates and resolves dependencies, risks, and blockers, and follows through on launch outcomes rather than stopping at code merge.
- Blockchain or wallet experience. Experience with wallets, blockchain, trading platforms, on-chain data services, or related systems. Understands addresses, public/private keys, mnemonics, transaction signing, broadcasting, on-chain confirmation, gas, and nonce; familiar with the transaction mechanics of at least one of EVM, Tron, or Solana, and with token standards such as ERC-20 and TRC-20. (Strong backend fundamentals and fast learning can offset gaps in blockchain coverage.)
- High security awareness. Sensitive to private-key, signing, permission, and user-asset security; familiar with replay protection, API authentication, tamper resistance, sensitive-data protection, and least-privilege principles. Actively considers malformed input, duplicate requests, privilege bypass, and data-leak risks when building transaction features.
- Independent production troubleshooting. Able to diagnose live issues via log analysis, metrics monitoring, distributed tracing, and thread/memory analysis; can form hypotheses and narrow scope even with incomplete information. Hands-on experience with performance degradation, timeouts, message backlogs, data inconsistencies, memory issues, or unstable third-party services.
- Engineering in the AI era. Willing to use AI coding tools to improve daily efficiency and able to judge whether AI output meets real business requirements before shipping it. Has a basic understanding of prompts, context management, RAG, AI agents, and MCP, or a genuine willingness to keep learning — treating AI as an engineering tool, not requiring an algorithm/model-training background.

`加分要求 (Preferred)` — 原文:

- Integration work on new public chains, new asset standards, or cross-chain protocols
- Familiarity with WalletConnect, DApp Browser, or signature-request handling
- Knowledge of MPC, multisig, hardware wallets, or TEE-based key-security schemes
- Experience with Swap, staking, cross-chain bridges, or DeFi aggregation
- Address risk detection, allow/deny lists, anti-fraud, or wallet risk-control experience
- High-concurrency transaction systems, blockchain node services, on-chain data indexing, or transaction-state-tracking systems
- Familiarity with RPC calls, block scanning, chain reorgs, transaction compensation, and reconciliation mechanisms
- JVM performance tuning, stability governance, or complex production-incident experience
- Cross-team collaboration with a track record of driving projects to delivery
- Real projects built with AI — e.g. AI code review, development agents, MCP servers, intelligent troubleshooting, or knowledge bases
- Follows developments in AI coding assistants and LLM applications and shares practical takeaways with the team

`其他條件 (Other)`:

- 2026-12-07 以 Greenhouse 公開 board API 取回全文, 當日仍在列. `source` 寫 `greenhouse`.

## 我的對位敘事 (Positioning Angle)

主軸走 `錢包資料層 + 交易一致性 + 對帳 + 高流量`. 用 ByteDance 錢包資料層的 `5M QPS`, `99.99%` SLO 與跨機房備援講可靠性, 用清算結算事故講排錯. 不要把法幣錢包說成鏈上或發卡經驗.
