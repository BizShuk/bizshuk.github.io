---
company: "OKX"
title: "Principal / Staff Engineer - Compliance"
department: "Engineering"
role_type: staff_ic
role_facing: internal
domain: crypto
job_post_id: "7736920003"
url: "https://job-boards.greenhouse.io/okx/jobs/7736920003"
source: greenhouse
posted: 2026-05-17
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: null
score: 60
status: not_applied
status_updated: 2026-12-07
---
# OKX - Principal / Staff Engineer - Compliance

[← 回到 OKX 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `60 / 100`
>
> `結論`: 合規工程的 Principal / Staff. 狀態機, 冪等, exactly-once, 對帳這條合規思維對得上錢包資料層. 但硬性還要求生產級 AI/ML 推論整合到 Java 服務, LLM RAG 用於 KYC, 以及 eval 紀律, 這些只有個人專案.
>
> `符合的部分`:
>
> - Java: Change Healthcare 約 4.5 年 (Spring Boot / MVC / Batch / Data).
> - 大規模高可用: ByteDance 錢包資料層全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO.
> - 錢包與交易一致性: ByteDance 錢包資料層的對帳, 交易一致性與跨資料中心交易資料備援; 另有清算結算服務重試造成鎖競爭事故的排查.
> - 微服務: 微服務治理, gRPC 與 Kitex, 共用框架.
> - AI: 2026/06 起的個人 Agent SDK, voice agent 原型與 iOS 工具 App (個人專案, 非生產).
>
> `不符合的部分`:
>
> - 生產級 AI/ML 模型推論整合進 Java 服務: 沒有.
> - LLM 應用模式用於政策 / KYC: 只有個人 SDK 與原型.
> - eval, 幻覺測試, prompt 回歸測試: 沒有生產紀錄.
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
| 職稱 (Title) | Principal / Staff Engineer - Compliance |
| 部門 (Department) | Engineering |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `crypto` |
| 分軌 (Track) | `business` (產品與應用開發) |
| 職級 (Level) | Principal / Staff |
| 地點 (Location) | 新加坡 (官方地點: Hong Kong, Hong Kong SAR; Singapore, Singapore) |
| 職缺編號 (Job Post ID) | `7736920003` |
| 原始連結 (Original Link) | [官方頁](https://job-boards.greenhouse.io/okx/jobs/7736920003) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未明示 |
| 學歷要求 (Min Qualification) | 未明示 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 發佈日期 (Posted) | 2026-05-17 |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

原文摘要: At OKX, we believe that the future will be reshaped by crypto, and ultimately contribute to every individual's freedom. OKX is a leading crypto exchange, and the developer of OKX Wallet, giving millions access to crypto trading and decentralized crypto applications (dApps). OKX is also a trusted brand by hundreds of large institutions seeking access to crypto markets. We are safe and reliable, bac

## 崗位職責 (Responsibilities)

原文:

- Formulate, select, and develop technical schemes for platform projects across the compliance domain — KYC onboarding flows, identity verification and refresh, sanctions / PEP / adverse-media screening, transaction monitoring, travel-rule, case management, and regulatory reporting — including AI/ML-powered features such as intelligent screening disambiguation, document verification, anomaly detection, automated risk scoring, and analyst-assist agents.
- Organize and coordinate resources, leading project research and development, troubleshoot problems, and ensure quality and timely completion — including delivery of AI model integration work within KYC, screening, and monitoring workflows.
- Facilitate cross-team communication and promote teamwork efficiency through code quality control and collaboration, including partnering with Data Science, Risk, and Legal to productionize models and ensure reliable, auditable inference infrastructure.
- Define where probabilistic AI is appropriate versus where deterministic logic is mandatory — and design the boundary cleanly so models assist without compromising auditability or enforcement integrity.
- Undertake team tasks and cultivate technical talents in the industry, with a focus on building AI engineering best practices across the compliance engineering team — patterns for agentic coding, prompt libraries, eval suites, and human-in-the-loop review of AI-generated work in a regulated environment.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- A compliance-first systems mindset — you instinctively reach for state machines, idempotency keys, exactly-once semantics, reconciliation jobs and immutable audit logs. You understand that in compliance, false negatives cost millions and false positives cost trust, and you design accordingly. Prior experience in KYC, AML, sanctions, fraud, or payments is a strong plus; experience surviving a regulatory audit is an even stronger plus.
- Daily, fluent use of modern AI coding tools — Claude Code, Cursor, GitHub Copilot, Codex CLI, or equivalents. You can describe the specific workflows you run, the failure modes you have hit, and the guardrails you have built around AI-generated code. AI fluency is required, not nice-to-have.
- Production experience integrating AI/ML model inference into Java services — REST/gRPC-based model serving, feature engineering pipelines, latency-sensitive inference optimization, graceful degradation, and drift / rollback playbooks.
- Hands-on experience with LLM application patterns — at least one of: RAG pipelines (vector store + retrieval + grounding) for policy / KYC / case lookup, agentic workflows (tool use, multi-step reasoning, validation loops) for analyst assistance, or LLM-based classification / extraction shipped to production.
- Discipline around AI output — you do not ship LLM features without evals, hallucination tests, prompt regression suites, and human-in-the-loop review for high-stakes decisions. You have an opinion on when to reach for a frontier model vs. a fine-tuned small model vs. a deterministic rule, and can defend that trade-off to a regulator.
- Exposure to LLM integration or AI agent frameworks is a strong plus — e.g. prompt engineering at the system level, RAG pipelines, or orchestrating AI workflows within a regulated environment.
- Good understanding of software engineering basics, distributed system principles, including CAP, consistency, idempotency, and exactly-once vs at-least-once semantics.
- Clear logic, quick thinking, and good communication skills — including the ability to write clearly for non-engineers (compliance officers, auditors, regulators).
- AI Proficiency Expectations & Interview Process
- AI fluency is a required engineering competency for this role, on the same level as ‘can write good Java’. We will assess it explicitly during the interview, and a strong showing here is a meaningful plus:
- AI-augmented workflow demo — walk us through how you use AI tools day-to-day. The prompts, the tasks you delegate to an agent vs. write yourself, how you review AI-generated diffs, and how you measure the impact (commit velocity, defect rate, test coverage). Concrete examples beat slogans.
- Live agentic exercise — a working session using the AI coding agent of your choice on a realistic compliance-flavoured problem. We look at how you scope, prompt, validate, and integrate AI output, not whether the agent gets it right first try.
- Design discussion with a probabilistic twist — expect at least one system-design question where the right answer involves deciding when not to use an LLM, and how to design the deterministic fallback. We hire engineers who can defend that boundary.
- Evaluation & guardrails — be ready to discuss an eval suite or guardrail you have built for an AI feature in production (e.g. an LLM-assisted SAR narrative drafting tool, an AI-assisted KYC document review step, or screening-hit disambiguation). If you have not shipped one, tell us how you would design it.

`加分要求 (Preferred)` — 原文:

- (官方頁未列)

`其他條件 (Other)`:

- 2026-12-07 以 Greenhouse 公開 board API 取回全文, 當日仍在列. `source` 寫 `greenhouse`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 生產級 LLM / ML 推論整合 | 舉證 | 把個人 Agent SDK 做成一個有 eval 的合規情境小專案 | 1-3 月 |
| KYC / 合規領域 | 技能 | 面試前讀 KYC / AML 流程, 用對帳與一致性經驗對位 | 1 月 |
| Principal 職級 | 規模 / 職級 | 以 Staff 定位投遞, 問清楚職級 | 不可短補 |

`缺了會怎樣`: 過篩機率中低; 若過篩, 面試會集中在上表缺口.

`怎麼補`: 把個人 Agent SDK 做成一個有 eval 的合規情境小專案.

`值不值得轉向`: 可作為拉伸選項, 但不應排在 `80` 分以上的主投之前.

## 我的對位敘事 (Positioning Angle)

主軸走 `大規模後端 + 個人 Agent SDK`. 清楚區分個人專案與生產經驗, 不要把原型說成生產 AI 系統.
