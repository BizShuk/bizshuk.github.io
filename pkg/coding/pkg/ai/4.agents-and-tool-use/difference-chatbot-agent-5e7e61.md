---
id: 4.agents-and-tool-use-difference-chatbot-agent-5e7e61
topic: 4.agents-and-tool-use
title: "What's the difference between a chatbot and an agent"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# What's the difference between a chatbot and an agent

## Question

What's the difference between a chatbot and an agent

## Answer

### 1. 核心控制迴圈與自主性 (Control Loop & Autonomy)
- **Chatbot (對話機器人)**：採用被動、單輪或對話輪次的**請求-回應 (Request-Response)** 模型。使用者輸入 Prompt，模型進行單次推論並回傳文字或多模態輸出，控制權隨即交還給使用者。自身不具備自主推進目標的控制迴圈。
- **Agent (智慧體)**：具備主動的**自主迴圈 (Autonomous Loop)**，典型如 ReAct (Reason + Act)、Plan-and-Execute 等。Agent 在接收到高階目標 (Goal) 後，會自主進行狀態感知、決策推論、工具調用、結果觀察，並持續迭代直到達成終止條件或目標。

### 2. 環境互動與副作用 (Environmental Interaction & Side Effects)
- **Chatbot**：操作邊界通常僅限於對話視窗 (Context Window) 內的文字生成，對外部系統是唯讀或完全隔離的，無直接副作用 (Side Effects)。
- **Agent**：具備與外部環境 (APIs、資料庫、檔案系統、瀏覽器、終端機) 互動的**工具使用 (Tool Use)** 能力，能夠發起具實質副作用的操作 (例如建立 Jira 工單、發送電子郵件、執行程式碼、修改資料庫記錄)。

### 3. 狀態與記憶體架構 (State & Memory Architecture)
- **Chatbot**：通常依賴線性對話歷史 (Chat History)，隨著對話增長透過 Sliding Window 或簡單 Truncation 處理上下文。
- **Agent**：維持複雜的結構化狀態，包含目標定義 (Goal)、拆解子任務清單 (Plan / TODOs)、工作記憶 (Working Memory / Scratchpad)、長期記憶 (Vector DB / Knowledge Graph) 以及環境回饋反思日誌。

### 4. 錯誤復原與動態適應 (Error Recovery & Adaptability)
- **Chatbot**：若回答錯誤或幻覺，需仰賴使用者在下一輪對話中指正並手動 Prompt 修正。
- **Agent**：具備自我修正機制 (Self-Correction)。當工具呼叫失敗或回傳異常時，Agent 能感知環境回傳的錯誤代碼，動態調整執行策略或更換參數重新嘗試。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
