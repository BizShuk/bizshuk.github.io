---
id: 4.agents-and-tool-use-set-limits-so-agent-doesn-run-63d94c
topic: 4.agents-and-tool-use
title: "How do you set limits so an agent doesn't run away with token spend"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you set limits so an agent doesn't run away with token spend

## Question

How do you set limits so an agent doesn't run away with token spend

## Answer

### 1. 硬性執行期配額 (Hard Runtime Quotas)
- **Token 預算上限 (Token Budget per Run)**：Harness 維護即時累加器：
  $$\text{TotalTokens} = \sum (\text{InputTokens} + \text{OutputTokens})$$
  設定單一使用者請求的硬上限 (如 100,000 Tokens)。超過時立即中斷模型調用。
- **最大迭代輪次 (Max Turn Limit)**：硬性限制 Agent 迴圈次數 (如 `max_turns = 20`)，防止邏輯死循環。
- **牆上時間逾時 (Wall-Clock Timeout)**：設定請求全局逾時 (如 120 秒)，超時強制取消所有非同步背景任務。

### 2. 死循環與停滯偵測 (Loop & Stagnation Detection)
- **重複呼叫特徵比對**：監控連續 3 輪工具呼叫的名稱與參數。若發現完全相同且回傳相同結果，判定為停滯循環。
- **語意重複偵測**：計算連續兩輪 Thought 內容的嵌入向量餘弦相似度。若相似度高達 0.98 以上且無進展，Harness 主動注入中斷提示詞：「你正陷入重複推論，請更換策略或結束任務。」

### 3. 租戶與組織層級的流控與計費防護 (Tenant-Level Rate Limiting & Billing Caps)
- 在 API Gateway / LLM Proxy 層實施：
  - 每分鐘 Token 數限制 (TPM, Tokens Per Minute)。
  - 每日/每月租戶帳單上限 (Daily/Monthly Spend Caps)。
  - 達到警戒水位 (如 80%) 時發出 Webhook 警報，達到 100% 時強制阻斷非關鍵 Agent 服務。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
