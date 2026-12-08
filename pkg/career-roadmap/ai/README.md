# AI Engineer Career Roadmap (Junior -> Director)

以 [Resume.md](../../resume/Resume.md) 與 [JD Library](../../resume/jd/README.md) 為事實基準, 建立 **AI Engineer (Applied AI / LLM Platform / Agents & Inference MLOps)** 從 **Junior -> Mid -> Senior -> Staff -> Principal / Engineering Manager -> Director** 的完整職涯晉升地圖, 並整合 [621 題 AI 企業面試題庫 (docs/)](docs/index.html).

- [互動式網頁版 (index.html)](index.html)
- [深度技術, 架構與系統設計實戰指南 (guide.md)](guide.md)
- [AI 企業面試題庫 621 題 · 13 主題 (docs/index.html)](docs/index.html)

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

> 依據 [jd_role_map.md](../../resume/docs/tutorials/jd_role_map.md): 履歷的核心優勢在「**高併發分散式平台工程 (Go/Java) + MLOps GPU 推理排程 + 跨 Provider AI Agent SDK 與語音代理實戰**」, 最適合從 **AI Platform / GenAI Infra / Applied AI Backend (`72-82` 分)** 切入, 不必假裝成基礎模型預訓練科學家.

### 1.1 可直接兌現的優勢 (Direct Leverage from Resume.md)

| 履歷事實 | 對應 AI 工程位置 | 可直接兌現的核心價值 |
| --- | --- | --- |
| AI Engineer (2026/06 ~ present): 多模型 (Gemini/Claude/GPT/Grok/MiniMax/DeepSeek/Qwen/ElevenLabs) 統一 Agent SDK + 2 款語音 Agent 原型 | `Senior / Staff` Applied AI & Agent Platform | 跨 Provider 抽象介面、Tool Calling 路由、System 1/2 模型分流、多模態/語音串流交付 |
| TSMC MLOps GPU 推理排程器 (`n` 任務排上 `m` GPU, 空位即時遞補) + Argo CD / Terraform + `<30` 行 / `>90%` 覆蓋率 | `Senior / Staff` AI Infra & Serving | 固定加速器預算下的推理佇列飽和排程、GitOps 可重現部署與嚴格測試紀律 |
| ByteDance 高併發資料層 (`~5M QPS`, `99.99%` SLO, 跨 DC 容錯, Data SDLC 降 `2` 職等) | `Staff` Enterprise AI Platform | 多租戶 AI Gateway 限流/背壓、PII/合規 Data SDLC、跨團隊無職權平台推廣 |
| Change Healthcare `5` 人 Tech Lead + 共用 EventBus / Secret Manager / Lambda 框架 + `~100` 場面試 | `Staff / EM` 橋接 | 共用 AI SDK / Guardrail 中介層抽象、團隊評審標準建立與技術人才評估 |

### 1.2 誠實邊界 (Do Not Claim)

嚴格對齊 [Resume.md](../../resume/Resume.md) 與 [competency_multiyear_roadmap.md](../../resume/docs/interview/competency_multiyear_roadmap.md):

- **無從零預訓練千億參數模型 / 千卡分散式訓練 (Megatron-LM / DeepSpeed ZeRO-3) 生產履歷**: 具備 LLM 應用、Agent 編排、GPU 推理排程與模型整合實戰, 不冒充 Pre-training Research Scientist.
- **TSMC GPU 排程屬 5 個月 MLOps 推理排程實戰, 不誇大為 CUDA Kernel / NCCL / TensorRT-LLM 核心編譯器專家**: 談 Serving 時對位排程策略、Batching、KV-Cache 容量規劃與可觀測性, 不宣稱手寫自訂 CUDA C++ Kernel.
- **企業規模 GenAI Eval 與 RAG 數值不可捏造**: 個人 Agent SDK 與語音原型屬於端到端驗證, 面對要求「百萬級企業 RAG 或大規模離線 Eval 平台數字」的 Staff 職缺時, 坦誠說明個人 SDK 與大廠平台經驗的邊界, 用既有工程測試紀律 (`>90%` 覆蓋率 + 確定性迴歸) 橋接.
- **直接帶人上限為 `5` 人**: 走 EM / Director 軌須先定位單一團隊 EM 再擴展幅度.

---

## 2. 新加坡 AI / GenAI / Platform JD 目標矩陣 (取自 pkg/resume/jd)

| 分數 | 公司 | 職缺 | 角色 / 對位重點 | JD 檔 |
| ---: | --- | --- | --- | --- |
| `82` | Singapore Airlines | Lead Software Engineer (AI, Ops and Resilience) | AI + Ops/Resilience 技術主導, 高可用與工程標準直接對位 | [查看](../../resume/jd/singapore_airlines/lead_software_engineer.ai_ops_resilience.md) |
| `81` | NUS | Senior Software Engineer, AICET | 進行中 (`🔎`): 教育 AI 平台後端與工程交付 | [查看](../../resume/jd/nus/senior_software_engineer.aicet.md) |
| `80` | foodpanda | Senior AI Engineer | 生產級 GenAI / Agent 後端系統與可靠工程 | [查看](../../resume/jd/foodpanda/senior_ai_engineer.686969.md) |
| `80` | Schonfeld | AI Platform Engineer | 量化機構 AI 平台、多模型接入與開發者工具 | [查看](../../resume/jd/schonfeld/ai_platform_engineer.ai_platform_engineering.md) |
| `77` | Agoda | Staff Software Engineer, GenAI | 共用模型入口、Agent 平台與 CI/CD 可靠系統 (Java/Go/Python) | [查看](../../resume/jd/agoda/staff_software_engineer.genai.md) |
| `77` | GovTech | SWE / Senior SWE, AI Products & Platform (MOE) | 公共部門 AI 產品平台與護欄治理 | [查看](../../resume/jd/govtech/software_engineer_senior_software_engineer.ai_products_platform_ministry_of_educati.md) |
| `74` | Airwallex | Staff AI Engineer | 企業 AI Agent 平台、Eval 與成本治理 | [查看](../../resume/jd/airwallex/staff_ai_engineer.ai.md) |
| `73` | Meta | Business Support Engineer - Meta Business Agents | 商業對話 Agent 診斷、API 與系統整合 | [查看](../../resume/jd/meta/business_support_engineer.business_agents.md) |
| `72` | Google | SWE III, Emergent AI Infrastructure (Google Cloud) | 雲端新興 AI 基礎設施與 GPU/Serving 調度 | [查看](../../resume/jd/google/software_engineer_iii.emergent_ai_infrastructure.md) |
| `72` | Zscaler | Staff SDE (PM - Security AI) | 企業安全 AI 應用與 Guardrail 平台 | [查看](../../resume/jd/zscaler/staff_software_development_engineer.md) |
| `69` | GIC | AVP/VP, AI Engineer | 主權基金內部 AI 應用與知識檢索平台 | [查看](../../resume/jd/gic/ai_engineer.technology_group.md) |
| `68` | HRT | Applied AI Engineer | 量化研究與工程輔助 AI 平台 | [查看](../../resume/jd/hudson_river_trading/applied_ai_engineer.research_development_platform.md) |
| `68` | QRT | Production Support Engineer — LLM Platform | 內部 LLM 平台生產維運、GPU 與排障 | [查看](../../resume/jd/qrt/production_support_engineer_llm_platform.technology_ai.md) |

---

## 技能樹總覽 (Skill Tree Diagram)

```mermaid
flowchart TD
    subgraph T1["Tier 1 · Junior (0-2 yrs)"]
        JR_API["Structured Outputs, Streaming SSE & Token Budgets"]
        JR_PROMPT["Deterministic Prompts, Context Window & Basic Evals"]
    end

    subgraph T2["Tier 2 · Mid (2-4 yrs)"]
        MID_RAG["Hybrid RAG (Dense + BM25 + Reranker) & Chunking"]
        MID_TOOL["Tool Calling, ReAct Loop, Retries & Fallback"]
    end

    subgraph T3["Tier 3 · Senior (4-8 yrs)"]
        SR_SDK["Multi-Provider AI Gateway & Unified Agent SDK"]
        SR_SERVE["GPU Inference Scheduling, Continuous Batching & KV-Cache"]
        SR_EVAL["Automated Eval Harness, LLM-as-Judge & OTel Tracing"]
    end

    subgraph T4["Tier 4 · Staff (8-12+ yrs)"]
        STF_SYS12["System 1 / System 2 Cost-Latency Routing & Guardrails"]
        STF_PLAT["Enterprise Agent Platform, Memory & PII Redaction SDLC"]
    end

    subgraph T5["Tier 5 · Principal IC vs EM Dual-Track Fork"]
        PRI_ARCH["Principal IC: Build vs Fine-Tune vs RAG & Model Portability"]
        EM_LEAD["EM: AI Product-Infra Delivery, Eval Culture & Safety Sign-off"]
    end

    subgraph T6["Tier 6 · Director (Org & Strategy)"]
        DIR_AI["Director: Token COGS/Margin, GPU CAPEX, EU AI Act & Org Design"]
    end

    JR_API --> MID_TOOL
    JR_PROMPT --> MID_RAG
    JR_PROMPT --> MID_TOOL

    MID_RAG --> SR_EVAL
    MID_TOOL --> SR_SDK
    JR_API --> SR_SERVE

    SR_SDK --> STF_SYS12
    SR_EVAL --> STF_SYS12
    SR_SERVE --> STF_PLAT
    SR_SDK --> STF_PLAT

    STF_SYS12 --> PRI_ARCH
    STF_PLAT --> PRI_ARCH
    STF_PLAT --> EM_LEAD

    PRI_ARCH --> DIR_AI
    EM_LEAD --> DIR_AI
```

---

## 3. 完整職涯階梯總覽 (Junior -> Director)

### 3.1 職級能力矩陣 (Level-by-Level Matrix)

| 職級 | 負責範圍 (Scope of Ownership) | 核心技術與架構能力 | 關鍵交付物 & KPIs | 晉升訊號 vs. 誠實邊界 / 反模式 |
| --- | --- | --- | --- | --- |
| **Junior**<br>(0-2 年) | 單一 Prompt 功能、API 封裝或資料前處理管線 | OpenAI/Anthropic/Gemini API、JSON Schema / Structured Outputs、SSE Streaming、Context Window 與 Token 預算、基礎 Python/Go 測試 | 穩定的單一 AI 端點、Unit Test 與黃金樣本斷言 · KPI: Schema 解析失敗率, TTFT | **訊號**: 不把 LLM 當黑盒魔法, 能處理超時/Rate Limit 與確定性格式驗證.<br>**反模式**: Prompt 硬編碼無版本控管, 盲目塞滿 Context, 無任何測試就上線. |
| **Mid**<br>(2-4 年) | 端到端 RAG 檢索管線或單一 Agent 工作流 | Chunking 策略、Embedding + BM25 Hybrid Search + Cross-Encoder Rerank、Tool Calling 迴圈限制 (`max_steps`)、Prompt Injection 基本防禦、基礎線上 Tracing | 端到端 RAG/Agent Feature (含 Citation 與 Fallback) · KPI: Retrieval Recall@K, 幻覺投訴率, P95 延遲 | **訊號**: 清楚區分「檢索失敗」與「生成失敗」, 先建小規模黃金測試集再調 Prompt.<br>**反模式**: 盲目調 temperature 而不查檢索召回率, Agent 無上限迴圈燒光預算. |
| **Senior**<br>(4-8 年) | 完整 AI 服務 (Multi-Provider Gateway / Voice Agent / Inference Tier) | 統一 Provider 抽象 SDK、Semantic Cache、vLLM / Continuous Batching / KV-Cache 記憶體估算與 GPU 排程、自動化 Eval Harness (Golden Dataset + 迴歸門檻)、OTel Span 追蹤 | 多模型路由 Gateway、GPU 推理排程器、CI 阻斷式 Eval Gate · KPI: GPU 利用率, TTFT/TPOT, Eval 迴歸率 | **訊號**: 用確定性工程 (快取/排程/Eval) 消滅 LLM 不確定性 (**對應 Shuk: TSMC GPU 排程 + 統一 Agent SDK**).<br>**反模式**: 每次換模型重寫整套業務碼, 靠人工「肉眼 vibe check」取代自動化評測. |
| **Staff**<br>(8-12 年+) | 全公司共用 AI 平台 / Agent 基礎設施與跨團隊 Guardrails | **System 1 (小型分類器/確定性規則) vs System 2 (大模型)** 分流降本架構、Multi-Tenant Token 配額與 Noisy Neighbor 隔離、PII Scrubbing 與 Red-Team 護欄、Fine-Tuning (SFT/LoRA/DPO) vs RAG 決策 | 全公司共用 LLM Gateway / Agent Runtime、PII 合規管線、Eval 平台 · KPI: 跨團隊採用率, 單位任務 Token 成本降幅, 零 PII 外洩 | **訊號**: 讓業務團隊接入平台比直連 API 更安全省事; 把成本、延遲與合規變成平台預設屬性 (**對應 Shuk: ByteDance Data SDLC + 跨框架抽象**).<br>**反模式**: 過度設計無人使用的複雜 Agent 框架, 忽略 Token 成本與延遲預算. |
| **Principal (IC)**<br>(12 年+) | 公司級 AI 技術藍圖、模型可攜性與 Compute 戰略賭注 | Build vs. Buy vs. Open-Weight Self-Hosting (TCO 算力損益平衡分析)、Model Portability (防單一供應商綁定)、Synthetic Data Flywheel 與長期架構邊界 | 2-3 年 AI 基礎設施策略白皮書、自建 vs API 算力 TCO 決策、育成多位 Staff AI 工程師 | **訊號**: 在模型每半年翻代下守住系統介面不腐化, 精準判斷何時該自託管開源權重 (DeepSeek/Qwen/Llama) 與何時買商業 API.<br>**反模式**: 追逐每週新論文重構系統, 算不清 GPU 折舊與維運人力 TCO. |
| **Engineering Manager**<br>(管理軌, 6-15 人) | 1-2 個 AI 產品/平台團隊的交付節奏、實驗文化與人員成長 | 跨職能協作 (MLE / Applied Scientist / Backend / PM)、不確定性專案研發節奏管理 (Timeboxed Spike -> Eval Gate -> Production)、招募校準與心理安全感 | 穩定的 AI 功能上線節奏、可重現 Eval 文化、DORA 與模型品質指標 | **訊號**: 建立「先定量 Eval、再擴流量」的工程紀律, 保護團隊免於無止盡的 Demo 許願池.<br>**反模式**: 把 POC Demo 當作生產級交付, 不給團隊做基礎 Eval 與監控的時間. |
| **Director**<br>(多團隊 / 組織級) | 多支 AI 平台/應用/MLOps 團隊、Token/GPU CAPEX 預算與 AI 法遵治理 | AI Unit Economics (Gross Margin vs. Token COGS)、GPU 算力採購與預留容量規劃、Team Topologies (AI Platform vs. Stream-aligned Product Teams)、EU AI Act / 企業資安與智財治理 | AI 驅動之 ARR/毛利率貢獻、GPU/Token COGS 佔營收比、零重大 AI 安全或合規事故 | **訊號**: 用財務毛利與合規風險語言和 CFO/CEO 對齊 AI 投資組合.<br>**誠實邊界**: 明確區分「平台/應用/GPU 排程治理」與「千卡預訓練基礎模型研發組織」. |

---

## 4. 實戰檢核清單 (Execution Checklist)

### Level 1–2: Junior / Mid (應用層確定性與檢索基礎)
- [ ] **Structured Output & Streaming**: 實作嚴格 JSON Schema 輸出解析、重試修復與 SSE Token 串流超時保護 (`TTFT` / Total Timeout).
- [ ] **Hybrid RAG 實戰**: 實作 Chunking (含重疊與 Metadata 過濾) + Dense Vector + BM25 RRF 融合 + Cross-Encoder Rerank, 並用 Recall@K / MRR 量測檢索而非盲調 Prompt.
- [ ] **Agent Loop 安全邊界**: 為 Tool Calling 設定 `max_steps`、單步 Timeout、Schema 參數驗證與冪等寫入保護 (高風險操作強制 Human-in-the-Loop).

### Level 3: Senior (多模型 SDK、GPU 推理排程與自動化 Evals)
- [ ] **統一 Provider 抽象層**: 封裝 OpenAI / Anthropic / Gemini / Open-Weight (vLLM) 成為統一介面, 支援 Fallback 熔斷與統一錯誤碼.
- [ ] **GPU 推理與排程**: 掌握 Continuous Batching、PagedAttention (KV-Cache 計算) 與固定 GPU 池的排程飽和度設計 (對位 TSMC MLOps 實戰).
- [ ] **自動化 Eval Harness**: 建置 CI 阻斷式黃金資料集評測管線 (確定性斷言 + LLM-as-a-Judge 校準 + 延遲/成本回歸門檻).

### Level 4–6: Staff / Principal / EM / Director (平台經濟學與治理)
- [ ] **System 1 / System 2 分流降本**: 用確定性規則 / 輕量小模型過濾 70-80% 簡單請求, 僅把高複雜度任務路由至昂貴大模型.
- [ ] **AI 安全與合規 SDLC**: 實作輸入/輸出 Guardrails、PII 脫敏管線、Prompt Injection 隔離 (System vs Untrusted Data 邊界) 與審計軌跡.
- [ ] **TCO 與自託管決策**: 能精算「商業 API 按 Token 計費」vs.「自託管 GPU (`H100/H200/B200`) Continuous Batching + 人力維運」的損益交叉點.

---

## 5. 推薦延伸閱讀與題庫入口 (Cross-References)

- **621 題企業真實面試題庫 (13 大主題)**: [AI Engineering Interview Questions (docs/index.html)](docs/index.html) · [按公司反向索引 (docs/by-company.md)](docs/by-company.md).
- **深度技術、雙語程式碼與 12 題架構問答 / 6 題 Grill-Me**: [guide.md](guide.md).
- **相關兄弟路線圖**: [Infra / Platform / SRE](../infra/README.md) · [General Business](../business/README.md) · [HFT & Trading](../hft/README.md).
- **完整履歷事證**: [Resume.md](../../resume/Resume.md).
