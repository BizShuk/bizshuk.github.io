---
company: "Rakuten"
title: "Principal Engineering Manager"
department: "AI & Data Division (AIDD) / AILab"
role_type: manager
role_facing: internal
domain: data_ai
job_post_id: "MCF-2026-2101992"
url: "https://www.mycareersfuture.gov.sg/job/information-technology/principal-engineering-manager-rakuten-asia-74d02c04f52aa74d462c66ea68665978"
source: mycareersfuture
posted: 2026-11-24
expiry: 2026-12-24
fetched: 2026-11-27
created: 2026-11-27
min_years: 5
education: null
score: 58
status: not_applied
status_updated: 2026-11-27
---
# Rakuten - Principal Engineering Manager

[← 回到 Rakuten 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `58 / 100`
>
> `結論`: 這是 AILab 的 people manager, 要對生產環境的 agent 生命週期負責, 不是 demo 團隊. 年資與帶人年數過得了正文門檻, 但 `Principal` 與 Tech Lead 跨兩級, 而且硬性要求明寫生產 LLM 不得是 pilot, 並要自有 eval. 通用的 `Python and/or TypeScript` 依 2026-12-06 規則算命中. 個人 Agent SDK 只能當相鄰作品, 不能當成已達標.
>
> `符合的部分`:
>
> - `8+ 年軟體工程`: 履歷 12+ 年.
> - `3+ 年管理工程師, 或對等的 tech lead 帶人`: Change Healthcare (2017/02-2021/09) 管 5 人, 並做過 30+ 輪面試. ByteDance (2023/01-2026/08) 職稱是 Tech Lead, 正文未要求這段必須掛 EM.
> - `分散式系統與後端基本功` (API, queuing, idempotency, observability, on-call): wallet 跨機房通道, 交易資料冗餘, event-driven 與 CloudWatch / EFK. `推論`: 履歷沒有把 on-call 寫成職務, 只證明做過可營運的後端.
> - `在模糊需求下交付, 並會砍 scope`: EU wallet 遷移先趕上期限, 再收成跨業務線可用的 change-region 流程.
> - `Python and/or TypeScript` 的程式能力, 仍要能讀寫生產程式: 依 2026-12-06 規則, 這是或條件, 通用 Python 要求算命中. 敘事只寫腳本與簡單測試, 不得寫成 Python 生產主力; TypeScript 沒有, 但不必兩邊都有.
>
> `不符合的部分`:
>
> - `Shipped and operated production LLM applications - not pilots`: Agent SDK, iOS 工具與 voice agent 是個人作品, 沒有企業流量, 失敗模式與量測. 這條是硬性, 不是加分.
> - `Agentic 深度` (tool calling, multi-step orchestration, state / context): 個人 SDK 有多 provider 介面, 沒有生產環境的狀態與上下文所有權.
> - `Evaluation frameworks`: 履歷沒有 offline eval, LLM-as-judge, human review loop, CI regression gating.
> - `Principal Engineering Manager` 的職級幅度: 直屬管理停在約 5 人且已隔數年, 之後沒有大型 EM 職稱. 這是跨兩級的結構性缺口, 不是工具可自學就能拉回 80.
>
> `投遞前必問`:
>
> - 正文最低資格是 `8+ 年` 與 `3+ 年` 帶人, MCF `minimumYearsExperience` 卻是 5. 履歷篩選用哪一個.
> - `production, not pilots` 是否接受尚未有外部用戶流量的 agent, 還是必須能講一條有 on-call 的線上系統.
> - 這個 Principal EM 的直屬人數, 以及 hire / performance 是不是 HR 意義上的用人權, 還是技術負責人掛管理職稱.
> - AILab 現有 agent 是否已上線. 若仍在從零建 eval, 職缺性質會從"接生產"變成"建第一條生產路徑".

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Rakuten (雇主原文 `RAKUTEN ASIA PTE. LTD.`) |
| 職稱 (Title) | Principal Engineering Manager |
| 部門 (Department) | AI & Data Division (AIDD) / AILab |
| 角色類型 (Role Type) | `manager` · `internal` · `data_ai` |
| 地點 (Location) | 新加坡 CapitaGreen, 138 Market Street, 全職. 正文未寫 remote |
| 職缺編號 (Job Post ID) | `MCF-2026-2101992` |
| 原始連結 (Original Link) | [MCF](https://www.mycareersfuture.gov.sg/job/information-technology/principal-engineering-manager-rakuten-asia-74d02c04f52aa74d462c66ea68665978) |
| 薪酬 (Package) | SGD 25,000 - 31,000 / 月 |
| 最低年資 (Min Experience) | MCF 欄位 `5 年`. 正文最低資格寫 `8+ 年`, 其中 `3+ 年` 帶人或對等 tech lead |
| 學歷要求 (Min Qualification) | 正文未寫. MCF `ssecEqa` 有代碼, 不把它當成學歷門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

`原文`: Rakuten Group 的業務涵蓋 e-commerce, fintech, communications, 約 1.8 billion members. Rakuten Asia 在新加坡 CBD, 負責廣告產品, 產品策略與資料管理.

AIDD 做 search, recommendation, data science, advertising, marketing, price 與 inventory optimization. AILab 要做使用者與內部業務單位會依賴的 AI 應用, 時間尺度比 demo 長.

`原文`: 這個位子存在的原因, 是補上"能動的 agent prototype"與"撐得住生產流量的 agent"之間的缺口. 管轄範圍寫的是完整生命週期: problem scoping, agent 與 tool design, evaluation harness, production hardening, launch, 以及上線後品質不要衰退.

## 崗位職責 (Responsibilities)

`Lead and grow the team`:

- 招募, 指導, 發展 AI engineers. 訂 competency, 給結構化回饋.
- 用 design review 與 code review 守技術門檻, 不能只靠授權.
- 建立 onboarding, 讓強的軟體工程師在 `[30]` 天內能做 agentic 工作. 方括號為原文.
- 誠實做績效, 包含"會做 prototype 但不會 ship"的人.

`Own delivery`:

- 對團隊 roadmap 的 scope, 順序與上線結果負責.
- 在開工前把模糊的業務需求拆成有成功標準的增量.
- 做並捍衛 build-vs-buy 與 framework 決策, 避免堆出團隊維護不了的 orchestration.
- 跑 release: staged rollout, guardrails, kill switch, 以及 AI 失敗模式的 incident response.

`Set the engineering standard for agentic systems`:

- Launch 的前提是 evaluation. 沒有能在使用者之前抓到 regression 的 eval suite, agent 不上線.
- 建立可重用資產: reference architecture, tool library, eval template, prompt / context pattern, 讓下一個 agent 比上一個便宜.
- 把 cost 與 latency 當一等約束: model routing, prompt caching, context compression, 每個 workflow 的 token budget.
- Observability: 每個 model call, retrieval step, tool invocation 都要能追溯, 並重建任一生產失敗.

`Partner across the organization`:

- 與 Product 定義非確定性功能的"好", 並對利害關係人設可達成的品質預期.
- 與 platform / infrastructure (inference, GPU, data) 談容量, serving 與資料存取.
- 與 Legal, Security, Risk 處理資料, PII 邊界, 以及會採取後果性動作之 agent 的 responsible-AI review.
- 把現場學習送回內部平台與工具 roadmap.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` - 原文 `Minimum qualifications`:

- `8+ 年`軟體工程, 含 `3+ 年`管理工程師, 或對等的 tech lead 且負有帶人責任.
- 上線並營運過生產 LLM 應用, `不是 pilot`. 要能描述一個具體系統, 它的失敗模式, 以及如何量測.
- Agentic 系統的實作深度: tool calling, 多步驟 orchestration, state 與 context 管理, 以及各自的實際限制.
- 直接做過或擁有過非確定性系統的 evaluation: offline eval set, LLM-as-judge 及其限制, human review loop, CI 裡的 regression gating.
- `Python` 與/或 `TypeScript` 的程式能力, 仍要能讀寫生產程式.
- 扎實的分散式系統與後端: API design, queuing, idempotency, observability, on-call.
- 在模糊情境下交付的紀錄, 判斷力足以砍 scope, 而不是靜默地錯過日期.
- 書面溝通足以向工程師與非技術主管解釋 AI 取捨.

`加分要求 (Preferred)` - 原文未另列 preferred. 不把職責或 MCF 自動 skill 標籤改寫成加分項.

`其他條件 (Other)`:

- 全職. 雇主為平等機會雇主, 原文列 sex, marital status, ethnic origin, sexual orientation, religious belief, age.
- 正文未寫工作准證, 語言或到勤天數.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 生產 LLM, 且不是 pilot | 舉證 | 不把個人 SDK 說成生產系統. 要補只能是有流量, 失敗模式與指標的系統 | 中期, 投遞前補不出所有權 |
| Eval 與 CI regression gating | 技能 | 替現有 agent 做一份 offline set 與上線門檻, 當作學習樣本 | 短期可做出樣本, 補不了生產擁有權 |
| Python 或 TypeScript 的生產深度 | 技能 | 這一檔不適合用主語言 Java / Go 硬換 | 中期 |
| Principal EM 的管轄與職稱 | 規模 / 職級 | 投遞前無法造出大型 EM 職稱 | 不可短期補 |

`缺了會怎樣`: 篩選者要的是能阻止"會 demo, 不會營運"的人當主管. 履歷目前最像跨機房資料平台的 Tech Lead, 加上一個個人 agent 介面. 硬性條文會把第二段讀成 pilot.

`怎麼補`: 最高槓桿的單一動作不是投這一檔, 而是先寫下一份可公開的 eval 筆記: 一個 agent workflow 的任務成功率, 工具呼叫失敗模式, 以及什麼情況會 kill switch. 沒有這份材料, 面試講不到正文要求的"描述一個具體系統".

`值不值得轉向`: 不值得為了這個職稱轉向. 管理與 `data_ai` 都已在既有軌道上, 缺的是生產 agent 的級距. 薪酬帶是這批裡高的, 只適合在有生產 agent 證據之後拿來對錨, 不列主投.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 標題 `Principal Engineering Manager` 與職責一致, 不是掛名的資深 IC. 要 hire, 績效, roadmap 與技術門檻 | `原文` |
| 影響範圍 (Scope) | 一個 AI 工程團隊的 agent 生命週期, 並影響平台, 法務與風險的介面. 不是全公司 | `原文` 寫 team 與跨組織夥伴. `推論` 未寫人數, 所以不是已知的大組織 |
| 組織位置 | 產品與內部營運都會依賴的 AI 應用, 偏新建能力而不是純維運 | `原文`: 從 prototype 跨到生產 |
| 業務壓力 | 集團要把 agent 放上 commerce, fintech 與內部操作, 且明確寫大多數團隊死在生產化 | `原文` |
| 成長天花板 | 上一級應是更大的 AI 工程組織負責人. 正文沒有寫出該層職稱 | `推論` |
| 風險與紅旗 | 職稱是 Principal, MCF 年資欄只有 5, 與正文 8+ 不一致. 方括號 `[30]` 天像未清掉的範本. 個人作品很容易在這條 JD 上被當成恰好是他們不要的 pilot | `原文` 年資不一致與 `[30]`. `推論` 範本痕跡 |

`角色本質`: 生產 agent 的工程經理, 用 eval 與 kill switch 對品質負責, 不是模型研究員, 也不是只做 prototype 的 tech lead.

## 機會 (Opportunities)

- `能力資產`: 若做成, 履歷會多出"企業生產 agent 的用人權與 eval 門檻", 這是現在沒有的舉證. 做不成則沒有資產, 因為個人 SDK 已經存在.
- `軌道轉換`: 不開新軌道. 它是既有管理軌加上 `data_ai` 的生產化版本.
- `市場訊號`: 庫內 `data_ai` 與 manager 職缺已多, 這一檔把"禁止 pilot"寫進硬性要求, 代表雇主開始用營運標準篩 AI 主管.
- `槓桿與網絡`: Rakuten 的 commerce 與 fintech 場景, 以及和 Legal / Security / Risk 的固定協作. 品牌對後續區域職缺有用, 但不能替代生產證據.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 用一頁寫清 Agent SDK 的邊界: 沒有外部生產流量, 沒有 on-call | 3 天 | 頁面能回答"這不是 pilot 條文要的系統" |
| 只在能指出一個生產失敗模式與指標時才投. 否則不投 | 投遞當下 | 沒有指標就沒有申請 |
| 向內推問直屬人數與 production 定義 | 2 週內 | 有書面或通話紀錄 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備 wallet 跨機房的 staged rollout 故事, 主動對照 kill switch, 並承認那不是 LLM | 面試前 | 能分開資料遷移與 agent release |
| 準備"會 prototype 不會 ship"的用人判斷, 用 Change Healthcare 的面試與回饋, 不編造 AI 績效案例 | 面試前 | 故事只使用真實發生過的面試與回饋 |
| 反問 eval 現況, token 預算與誰有權按 kill switch | 每輪結尾 | 問到擁有者職稱 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 列出在飛或即將上線的 agent, 各缺哪一種 eval | 阻止沒有 eval 就 launch |
| 60 天 | 一個 workflow 的 token 預算與 rollback 條件寫進 release 檢查單 | cost, latency, kill switch |
| 90 天 | 一份 onboarding 對照 `[30]` 天: 強後端工程師要會的 tool, eval 與 incident 項目 | 團隊能 ship 而不只會 demo |

`1-3 年`:

```mermaid
flowchart LR
    A["Tech Lead 加個人 Agent SDK"] -->|"只在有生產 agent 證據後投"| B["Principal EM, AILab"]
    B -->|"累積 eval 門檻與用人權"| C["更大的 AI 工程組織"]
    B -->|"發現管轄只是單隊救火"| D["回到 Staff 或 Lead IC"]
```

到達下一步所需的證據:

- 至少一個非個人的 agent 在生產環境有 eval gate, 事故紀錄與成本數字.
- 直屬工程師的招募與績效紀錄, 規模要大於過去的 5 人團隊才撐得起 Principal.

## 我的對位敘事 (Positioning Angle)

順序: 先講 12 年後端與 Change Healthcare 的 5 人管理, 再講 ByteDance 把一次性遷移收成跨團隊平台, 最後才講個人 Agent SDK, 並立刻說它沒有企業流量. 不要把 SDK 放在第一句.

必須主動處理的弱點: Principal 職級, 以及"not pilots". 不迴避中間幾年沒有 EM 職稱. Python / TypeScript 被問到時直接說主語言是 Java 與 Go, 不把 LeetCode 的 Python 說成生產能力.
