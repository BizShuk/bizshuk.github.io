---
company: "Binance"
title: "AI Intrusion Detection Engineer"
department: "AI-Data Services"
role_type: ic
role_facing: internal
domain: crypto
job_post_id: "5040880101"
url: "https://job-boards.eu.greenhouse.io/binance/jobs/5040880101"
source: greenhouse
posted: 2026-12-07
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 3
education: bachelor_cs
score: 42
status: not_applied
status_updated: 2026-12-10
---
# Binance - AI Intrusion Detection Engineer

[← 回到 Binance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `42 / 100`
>
> `結論`: AI / ML 工程職缺, 履歷只有 GPU 推論排程與個人 Agent 專案, 缺模型訓練與 RAG 生產經驗. 職級偏 Mid, 低於履歷資歷 (12+ 年), 屬往下走的位子, 薪酬錨點也會偏低. 結構性缺口大, 見缺口分析, 不建議投.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
> - `可觀測性`: DataDog / Prometheus / Grafana / EFK / Jaeger 實戰, 端到端監控 service, DB, binlog, MQ.
> - `AI 輔助開發`: 日常 AI-native 開發, 自寫 Agent SDK (MCP, Google GenAI ADK 後端); 不含 RAG, 向量搜尋, 評測.
>
> `不符合的部分`:
>
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `Python 作為主力`: 履歷 Python 只到腳本與簡單功能測試, 不可主張 Python 生產開發.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 出勤安排 (原文): `- Remote-first, work-from-home arrangement (may vary depending on the nature of the role and team)`
> - 職級低於履歷資歷, 面談可能被認為 overqualified.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Binance |
| 職稱 (Title) | AI Intrusion Detection Engineer |
| 部門 (Department) | AI-Data Services |
| 角色類型 (Role Type) | `ic` · `internal` · `crypto` |
| 分軌 (Track) | `ai` |
| 職級 (Level) | Mid |
| 地點 (Location) | Australia; Hong Kong; Japan; Singapore; Taiwan |
| 職缺編號 (Job Post ID) | `5040880101` |
| 原始連結 (Original Link) | [Greenhouse](https://job-boards.eu.greenhouse.io/binance/jobs/5040880101) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 3+ 年 (原文) |
| 學歷要求 (Min Qualification) | 原文提及學位 (見任職要求) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-12-07 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Binance is a leading global blockchain ecosystem behind the world’s largest cryptocurrency exchange by trading volume and registered users. We are trusted by 300+ million people in 100+ countries for our industry-leading security, user fund transparency, trading engine speed, deep liquidity, and an unmatched portfolio of digital-asset products. Binance offerings range from trading and finance to education, research, payments, institutional services, and more. Our mission is to increase the freedom of money and financial access for people around the world.

## 崗位職責 (Responsibilities)

- This role requires both security and AI depth. You will use large language models, agents, and machine learning to build and continuously improve an AI-driven intrusion detection system. The goal is to detect and respond to intrusions earlier and more accurately — across both our exchange infrastructure and our own AI systems.
- Build AI-driven intrusion detection. Design and ship detection solutions based on machine learning and LLMs, covering hosts, networks, cloud environments, and business systems. The goal is to surface unknown threats.
- Build detection agents. Develop agents for intrusion detection, including the agent harness, detection and tracing tooling, skills, and post-training of detection models (SFT, RL, etc.), so that agents can autonomously perform alert triage, correlation analysis, and attack attribution.
- Data and effectiveness evaluation. Build security datasets and evaluation sets, and define metrics such as detection rate, false-positive rate, and triage accuracy. Drive continuous iteration of detection models and agents, and ship them to production.
- Threat research and detection coverage. Track the latest attacker tradecraft and novel AI-enabled attacks. Turn research findings into detection capability and close detection blind spots.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- Master's degree or above in Computer Science, Cybersecurity, AI, or a related field; 1–3+ years of experience in AI and security.
- Strong AI fundamentals: hands-on with LLMs and agent development, plus experience with model post-training (SFT, RL, etc.).
- Strong security fundamentals: practical experience in intrusion detection, threat hunting, or security operations.
- Real project experience applying AI to intrusion detection or security operations, with the ability to explain the design, the data, and the measured outcome.
- Proficient in Python and Java; experienced with large-scale log and security data processing.

`加分要求 (Preferred)` — 原文加分區:

- Security experience at a crypto exchange, a financial institution, or a large internet company.
- Hands-on delivery of LLM-agent-based automated alert triage, attribution, or an intelligent SOC.
- Papers published at top security or AI conferences, or high-quality relevant open-source projects.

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

- 地點 / 出勤: Australia; Hong Kong; Japan; Singapore; Taiwan. 原文: `- Remote-first, work-from-home arrangement (may vary depending on the nature of the role and team)`
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由履歷對照原文的規則式評分產生, 逐項證據來自 [Resume.md](../../Resume.md), `未逐條人工校對的部分以原文為準`.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| Python 作為主力 | 技能 | 寫一個 Python 生產服務專案 | 3-6 個月 |

`缺了會怎樣`: AI / ML 工程職缺, 履歷只有 GPU 推論排程與個人 Agent 專案, 缺模型訓練與 RAG 生產經驗. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 做 RAG + 評測專案; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 不值得轉向, 分數低且軌道不同.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 分散式系統與高流量 + Java / Spring`. 不可主張: Python 生產開發 (只說用在腳本與簡單功能測試). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
