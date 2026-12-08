---
id: 4.agents-and-tool-use-difference-short-term-long-term-memory-09386d
topic: 4.agents-and-tool-use
title: "What's the difference between short-term and long-term memory in an agent"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# What's the difference between short-term and long-term memory in an agent

## Question

What's the difference between short-term and long-term memory in an agent

## Answer

### 1. 範疇與生命週期 (Scope & Lifetime)
- **Short-Term Memory (短期記憶 / 工作記憶 / Working Memory)**：
  - 生命週期：僅存在於當前任務、會話 (Session) 或執行迴圈內。任務結束即重置或清空。
  - 核心功能：追蹤當前對話歷史、工具呼叫歷程 (Tool Calls & Observations)、當前規劃草稿 (Scratchpad) 與即時變數。
- **Long-Term Memory (長期記憶 / 持久化記憶)**：
  - 生命週期：跨會話 (Cross-Session)、跨任務甚至永久儲存。
  - 核心功能：記錄使用者個人特徵 (User Profile / Preferences)、歷史任務經驗 (Episodic Reflection)、領域實體關係 (Semantic Knowledge Graph) 與過往解決方案知識庫。

### 2. 儲存載體與硬體分層 (Storage Substrate)
- **Short-Term Memory**：直接存在於 LLM 的 **Context Window (RAM / KV-Cache)** 中。所有短期記憶內容均參與 Self-Attention 機制的直接權重計算。
- **Long-Term Memory**：儲存在外部持久化資料庫中：
  - **情節記憶 (Episodic Memory)**：向量資料庫 (Vector DB，儲存過往經驗嵌入向量)。
  - **語意記憶 (Semantic Memory)**：圖資料庫 (Graph DB) 或關聯式資料庫 (儲存實體屬性與事實)。

### 3. 檢索與寫入機制 (Retrieval & Ingestion Mechanism)
- **Short-Term Memory**：由 Harness 於每次迴圈迭代時，將最新的觀察與推論以對話訊息格式追加至 Context Array。
- **Long-Term Memory**：
  - 讀取：透過 RAG、語意搜尋 (Cosine Similarity) 或圖查詢 (Cypher) 動態檢索最相關 Top-K 記憶片段，動態注入當前 Context。
  - 寫入：非即時全量寫入，通常透過非同步 Agent 背景定期萃取、去重、整合並打分後持久化。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
