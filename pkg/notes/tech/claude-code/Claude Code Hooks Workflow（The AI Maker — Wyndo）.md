# Claude Code Hooks Workflow（The AI Maker — Wyndo）

## Brief and link

- **完整連結**：https://aimaker.substack.com/p/claude-code-hooks-workflow
- **內容簡介**：該篇 Substack 文章目前設有付費牆（Paywall），系統無法直接抓取完整內文。以下依據 Anthropic 官方技術文件整理 Claude Code Hooks Workflow 的核心架構：透過在 `.claude/settings.json`（或全域 `~/.claude/settings.json`）註冊生命週期事件（Lifecycle Events），將原本依賴 LLM 記憶的 `CLAUDE.md` 指令，轉化為確定性（Deterministic）且強制執行的自動化程式閘門與驗證迴圈。

## Keypoints

- **確定性控制（Deterministic Enforcement）vs. 提示詞引導**：`CLAUDE.md` 與 Skills 屬於建議性質的 Context 引導；Hooks 則是在特定生命週期事件發生時強制觸發 Shell 指令、HTTP Webhook、Prompt 檢查或 Subagent 驗證，且在未回傳錯誤或輸出前不會額外消耗 Context Window。
- **核心生命週期事件（Lifecycle Events）**：
  - `SessionStart` / `SessionEnd`：在 Session 啟動、恢復或結束時，自動注入環境變數、動態規範提醒或清理暫存資源。
  - `PreToolUse` / `PermissionRequest`：在 Bash、Edit、Write 等工具實際執行前攔截，用於阻擋高風險指令、保護 `.env` 等敏感檔案，或自動核准安全操作。
  - `PostToolUse` / `PostToolUseFailure`：在工具執行後立即觸發，常見於對異動檔案自動執行 Formatter（如 Prettier、`gofmt`）、Linter 或寫入稽核紀錄。
  - `PreCompact` / `PostCompact`：在 Context Compaction（上下文壓縮）前後備份對話紀錄，或重新注入關鍵架構規則，防止長對話失憶。
  - `Stop` / `SubagentStop`：在 Claude 準備結束當前回合時強制攔截，自動執行單元測試或編譯驗證；若檢查失敗則將錯誤訊息回傳給 Claude 繼續修正，建立自動化 Self-Verification Loop。
  - `Notification`：當 Claude 等待權限確認或進入閒置狀態時，推播桌面或外部通知。
- **Exit Code 與 JSON 控制協議**：Hook 腳本透過 `stdin` 接收 JSON 格式的事件資料，並以 Exit Code 控制後續流程（`0` 代表放行；`2` 代表阻擋操作並將 `stderr` 錯誤原因餵回給 Claude 修正），亦可輸出結構化 JSON（`permissionDecision`: `"allow"`、`"deny"` 或 `"ask"`）實現細粒度權限治理。
- **可組合的自動化流水線（Composable Pipelines）**：實務上常將 `PreToolUse`（資安防護閘門）、`PostToolUse`（自動程式碼格式化）與 `Stop`（自動測試驗證）結合 Skills 與 MCP Servers，串接出可靠的端到端開發流水線。

## References

- [目標文章（Paywall 限制）— Claude Code Hooks Workflow (The AI Maker / Wyndo)](https://aimaker.substack.com/p/claude-code-hooks-workflow)
- [官方入門指南 — Automate actions with hooks (Claude Code Docs)](https://code.claude.com/docs/en/hooks-guide)
- [完整技術規格 — Hooks reference (Claude Code Docs)](https://code.claude.com/docs/en/hooks)
- [擴充架構總覽 — Extend Claude Code (Claude Code Docs)](https://code.claude.com/docs/en/features-overview)
