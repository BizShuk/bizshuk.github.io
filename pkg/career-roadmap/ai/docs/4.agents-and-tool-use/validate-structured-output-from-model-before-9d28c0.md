---
id: 4.agents-and-tool-use-validate-structured-output-from-model-before-9d28c0
topic: 4.agents-and-tool-use
title: "How do you validate structured output from a model before acting on it"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you validate structured output from a model before acting on it

## Question

How do you validate structured output from a model before acting on it

## Answer

### 1. 解碼階段的語法約束 (Generation-Time Constrained Decoding)
- **約束解碼 (Constrained Decoding / CFG / JSON Schema Mode)**：利用推論引擎層級的語法引導 (如 Outlines、llama.cpp BNF grammar、OpenAI Structured Outputs)。
- 原理：在 Softmax 採樣階段，根據 JSON Schema 構建的有限狀態機 (FSM)，將不符合語法規格的 Token Logits 遮罩為 $-\infty$，從數學上 100% 保證輸出的 JSON 格式符合 Schema 結構，消除語法層級的 Malformed Output。

### 2. 執行期架構驗證 (Runtime Schema Validation)
- 即使語法正確，欄位型態、數值邊界與正規表達式仍需於 Runtime 驗證：
  - Python：使用 **Pydantic** / **Instructor** 進行結構與型態反序列化。
  - TypeScript：使用 **Zod** 進行 Parse & Validate。
  - Go：使用結構體 Tag 與 `go-playground/validator`。
- 檢查非空值、枚舉範圍 (Enums)、數值上下限 (Range constraints) 與字串格式 (UUID, Email, Regex)。

### 3. 語意與商業邏輯校驗 (Semantic & Business Rule Invariants)
- 語意層級驗證無法僅靠 JSON Schema 完成：
  - 存在性檢查：工具參數指涉的資源 ID 是否真實存在於資料庫中。
  - 權限約束：發起操作的租戶是否有權限存取該資源。
  - 狀態相容性：目標資源目前狀態是否允許該操作 (例如不能對已退款的訂單執行再次退款)。

### 4. 自我修正回饋迴圈 (Self-Correction Retry Loop)
- 若驗證失敗，切勿直接崩潰或由使用者介入：
  1. 將驗證器產生的精確錯誤訊息 (Validation Error Message) 作為 System/User 訊息回填至 Context。
  2. 提示模型：「你輸出的參數違反以下約束：[詳細錯誤]，請修正後重新輸出符合規格的 JSON。」
  3. 限制自我修正重試次數 (通常 2~3 次)，避免無限循環。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
