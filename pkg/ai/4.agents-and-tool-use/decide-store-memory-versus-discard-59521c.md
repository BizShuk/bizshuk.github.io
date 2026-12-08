---
id: 4.agents-and-tool-use-decide-store-memory-versus-discard-59521c
topic: 4.agents-and-tool-use
title: "How do you decide what to store in memory versus what to discard"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you decide what to store in memory versus what to discard

## Question

How do you decide what to store in memory versus what to discard

## Answer

### 1. 記憶分類與留存準則 (Memory Taxonomy & Retention Rubric)
- **應持久化保存的內容 (Retain / Store)**：
  - **穩定偏好 (User Preferences & Constraints)**：使用者的編碼慣例、語言習慣、環境設定、特定業務規則。
  - **關鍵成果與里程碑 (Milestones & Artifacts)**：任務完成的最終輸出、生成的結構化資料、已確認的事實。
  - **經驗反思 (Meta-cognition / Reflections)**：任務失敗的根本原因、成功路徑的高階步驟總結 (用於 Few-shot 引導)。
- **應即刻或過期丟棄的內容 (Discard)**：
  - **過渡態推論 (Intermediate Scratchpad Reasoning)**：思考鏈 (Chain-of-Thought) 的草稿文字。
  - **龐大未過濾的原始工具回傳 (Raw Tool Payloads)**：完整的 HTML 原始碼、數萬筆原始資料庫查詢結果、除錯日誌。
  - **易失性短暫狀態 (Ephemeral State)**：暫存變數、單次使用的驗證碼、即時網路連線狀態。

### 2. 非同步記憶萃取管線 (Async Extraction Pipeline)
- 絕不要將 Raw Conversation 直接傾倒至長期儲存。
- 採用背景「記憶管理者 (Memory Consolidation Worker)」：
  1. 對話結束或階段完成時觸發。
  2. 使用小型模型 (如 GPT-4o-mini / Claude Haiku) 根據 Prompt 指令抽取關鍵實體與事實 (三元組：Subject-Predicate-Object)。
  3. 與現有長期記憶進行語意去重 (De-duplication) 與衝突消解 (Conflict Resolution)。

### 3. 記憶重要度打分與遺忘機制 (Importance Scoring & Decay)
- 借鏡 Generative Agents 記憶模型：
  $$\text{Score} = w_{\text{recency}} \cdot \text{Recency} + w_{\text{importance}} \cdot \text{Importance} + w_{\text{relevance}} \cdot \text{Relevance}$$
- 對低存取頻率、低重要度且時間久遠的陳舊記憶執行 TTL (Time-To-Live) 到期清理或權重衰減。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
