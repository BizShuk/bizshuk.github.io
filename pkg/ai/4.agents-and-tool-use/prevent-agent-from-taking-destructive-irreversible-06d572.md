---
id: 4.agents-and-tool-use-prevent-agent-from-taking-destructive-irreversible-06d572
topic: 4.agents-and-tool-use
title: "How do you prevent an agent from taking a destructive or irreversible action by mistake"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# How do you prevent an agent from taking a destructive or irreversible action by mistake

## Question

How do you prevent an agent from taking a destructive or irreversible action by mistake

## Answer

### 1. 最小權限原則與憑證分離 (Least Privilege & Credential Separation)
- 絕不給予 Agent 全功能 Admin API Key。
- 將讀取與寫入權限分離：一般對話與分析階段僅配發唯讀憑證 (Read-Only Token)；具有變更權限的工具需要獨立授權或限縮在嚴格的租戶/資料夾範圍。

### 2. 爆炸半徑控制 (Blast Radius Containment)
- **數值與範圍硬限制**：例如轉帳金額單次上限不得超過 $100，刪除操作單次不得超過 5 個檔案，發送通知單次受眾不得超過 10 人。
- **環境隔離 (Environment Isolation)**：預設操作僅能在 Sandbox / Staging 環境中執行，對 Production 環境的寫入必須經過嚴格的白名單與核准機制。

### 3. 人機協同審批閘門 (Human-in-the-Loop, HITL Approval Gates)
- 將操作標註風險等級 (Tier 1 唯讀、Tier 2 可逆修改、Tier 3 不可逆/破壞性操作)。
- 針對 Tier 3 操作 (如刪除資料庫、重設密碼、對外發布公告)：
  1. Agent 進入 `PAUSED` 狀態，生成結構化變更預覽 (Diff Preview)。
  2. 系統向使用者或授權管理者發送確認提示。
  3. 唯有在收到帶有合法數位簽署的確認訊號後，執行引擎才釋放動作並提交執行。

### 4. 軟刪除與可逆性架構 (Soft Deletes & Reversible Architecture)
- 盡可能以「可逆動作」取代「不可逆動作」：
  - 刪除操作實作改為 `mark_as_archived` 或移入資源回收筒。
  - 檔案修改前自動於底層 Git 或物件儲存庫建立快照 (Snapshot)，確保即便 Agent 誤寫程式碼，也能隨時執行一鍵復原 (One-Click Rollback)。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
