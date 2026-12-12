# Claude-Mem

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/thedotmack/claude-mem |
| Type | `project` |
| Author / License | Alex Newman (`plugin/.claude-plugin/plugin.json:6`) / `Apache-2.0` |
| Stats | `122,035` stars, `10,651` forks, `140` open issues, last commit `2026-12-06`, latest release `v17.2.4` (`2026-12-04`) (`2026-12-07` via GitHub API) |
| Noted | `2026-12-07` |
| Brief | 給 Claude Code 與多種 coding agents 用的自動 cross-session 記憶 plugin, 以背景 observer LLM 壓縮 tool 活動並提供漸進式 MCP 檢索 |

## 摘要 (Summary)

`Claude-Mem` 是透過 hooks 自動攔截 tool 呼叫, 交給獨立背景 observer LLM 壓縮成結構化 observation 與 session summary, 再於下次 `SessionStart` 注入精簡 index 的自動記憶系統. 最大優勢是對 Claude Code 原生開箱即用, 並以三步驟 progressive disclosure (`search` -> `timeline` -> `get_observations`) 與 `10,000` 字元 budget 控制主對話 token 耗用; 最大限制是背景 observer 每次對話持續累積耗費額外 LLM token, runtime 相依較重 (`Node + Bun + uv/chroma-mcp`), 且預設 `PostHog` telemetry 開啟, secret 自動遮罩關閉. 與同類工具相比: [MemPalace](mempalace.md) 主張零 LLM 呼叫的逐字儲存與本機 ONNX embedding, [AgentMemory](agentmemory.md) 偏重常駐 server 下的跨 agent 協調與四層衰減, [memsearch](memsearch.md) 以每日 `.md` 為單一真實來源並以 Milvus 建置可重建索引, [GBrain](../gbrain.md) 則是針對 Markdown/Obsidian 知識庫的 `brain-first` 知識圖譜而非自動攔截 tool I/O. 建議 `採用` 作為 Claude Code 單一主力自動 session 記憶引擎, 前提是關閉預設 telemetry, 開啟 secret redaction, 並避免與其他工具的 auto-save hooks 並存.

## 它是什麼 (What is it)

Claude Code 跨 session 後容易遺忘先前決策與解過的 bug, 若把完整歷史硬塞進 context 又會迅速爆掉視窗. `Claude-Mem` 在主 agent 旁掛載一套事件驅動 pipeline: hooks 捕捉互動, 本機 Bun HTTP worker 佇列處理並驅動 observer model 萃取精要, 存入 SQLite FTS5 與本機 Chroma 向量庫, 下個 session 僅帶入精簡時間線並讓 agent 按需透過 MCP 展開. 注意 npm 套件上的 `claude-mem` CLI 負責安裝與管理, 實際運作核心是包含 hooks, worker 與 skills 的 plugin 組合 (`package.json:29-80`).

| 元件 | 機制與位置 | 職責 |
| --- | --- | --- |
| Hooks | `plugin/hooks/hooks.json:6-184` | 監聽 `Setup`, `SessionStart`, `UserPromptSubmit`, `PostToolUse`, `PreToolUse`, `Stop`, `SubagentStop`, `SessionEnd` |
| Worker | `bun:sqlite` HTTP service (`127.0.0.1:37701`) | 管理 session 佇列, 執行 observer, 提供 `/viewer` 與 My Work UI, 處理 auto-update 與 sync |
| Observer | `ClaudeProvider`, `OpenRouter`, `Gemini`, `Codex`, `OpenAICompat` | 背景 LLM agent, 將 tool I/O 轉成 observation 與 session 總結 |
| Storage | `~/.claude-mem/claude-mem.db` (FTS5) + `chroma-mcp` (`uvx`) | 雙軌儲存關鍵字與向量索引 (`CLAUDE_MEM_RUNTIME=server` 可接 Postgres + pgvector) |
| MCP & Skills | `src/servers/mcp-server.ts`, `plugin/skills/mem-search/SKILL.md` | 提供 `search`, `timeline`, `get_observations`, `smart_*` AST 導覽, `save_memory`, `work_state_*` |
| 設定 | `~/.claude-mem/settings.json` (`src/shared/SettingsDefaultsManager.ts`) | 控制 provider, model, `CLAUDE_MEM_MODE` (如 `code--chill`, `code--zh`), 隱私與過濾規則 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 檢索品質與漸進式展開 | 三層檢索大幅省 token, relevance 模式有 Chroma + FTS5 RRF 融合排序, 含 `smart_*` AST 導覽 | 預設 `all-MiniLM-L6-v2` 偏重英文且 FTS5 `unicode61` 對中文須降級 `LIKE`, 預設 90 天視窗過濾舊資料 | 架構嚴謹可省主視窗, 繁中語意檢索受限 |
| Token 與額外 LLM 成本 | 主對話 `SessionStart` 上限 `10,000` chars, 支援 `code--chill`, tier routing 與 tool/subagent 過濾 | 背景 observer 每 generation 對話累積至 `100,000` chars (約 `26K tokens`/turn), Claude 預設 batch 為 `1` | 主對話省 token, 成本轉嫁至背景 observer |
| 隱私與 Telemetry/雲端預設 | `<private>` 標籤線性剝除並可阻斷儲存, Cloud Sync 為 opt-in, telemetry 具路徑與錯誤遮罩 | `PostHog` telemetry 預設 opt-out 開啟且啟用 IP geoip, secret redaction 預設關閉, 安裝器預設推 `cmem` hosted | 需手動調整設定才能達嚴格本機隱私標準 |
| 整合方式與維運負擔 | Claude Code 原生開箱即用, 支援近 20 種 agent/IDE, 具 supervisor 與自癒重啟 | 綁定 `Node + Bun + uv/chroma-mcp` 三套執行環境, 雙常駐程序與 DB 膨脹 (`~283 MiB`), 與他牌 hooks 互斥 | 整合度最高但最重型, 單裝一套即可 |

### 檢索品質與漸進式展開

- 證據:
  - `src/servers/mcp-server.ts:729-836` 與 `plugin/skills/mem-search/SKILL.md:37-100`: `mem-search` 強制規範三步驟檢索: `search` 取 index (估計每筆 `~50-100 tokens`, `未實測`) -> `timeline` 取前後脈絡 -> `get_observations` 只對選定 ID 取全文 (估計每筆 `~500-1,000 tokens`, 單次上限 `100` 筆, `未實測`). 同 server 另整合 `smart_search`, `smart_outline`, `smart_unfold` (`src/servers/mcp-server.ts:1048-1182`) 使用 tree-sitter 解析 AST 摺疊程式碼.
  - `src/services/worker/search/SearchOrchestrator.ts:121-218`: 當 `orderBy === 'relevance'` 時, 以 Chroma 向量候選與 SQLite FTS5 關鍵字結果做 Reciprocal Rank Fusion (`fuseByReciprocalRank`), 確保精確識別字不被 embedding 漏掉; 若為 `date_desc`/`date_asc` 則先查 Chroma 再以 `supplementEmptyCategories` 從 SQLite 補齊空類別.
  - `src/services/worker/search/types.ts:6-13` 與 `src/shared/SettingsDefaultsManager.ts:784`: 無指定日期的語意與時間軸搜尋預設套用 `90` 天視窗 (`RECENCY_WINDOW_MS`, `CLAUDE_MEM_SEARCH_RECENCY_DAYS: '90'`).
  - `src/services/sqlite/search-query.ts:1-35` 與 `src/services/worker/search/SearchOrchestrator.ts:223-224`: SQLite FTS5 使用 `unicode61` tokenizer 無法斷詞 CJK, 泰文, 韓文等 `UNSEGMENTED_SCRIPT`, 程式碼改以 `buildSubstringClause` 降級為 `LIKE %term%` 子字串掃描; `SettingsDefaultsManager.ts:754-755,778-779` 亦指出預設 `all-MiniLM-L6-v2` 為英文調校模型, 且 `SearchOrchestrator.ts:223-224` 註記 CJK 查詢在 Chroma 中容易出現 prompts 擠掉 observations 的現象.
  - `src/services/context/ContextBudget.ts:9,18,56-129`: `SessionStart` 注入字元硬上限為 `10,000` chars (預留 `512` chars 給系統 banner), 超出時依序裁剪 full narrative -> last summary -> last message -> sessions -> 折半 observations.
- 優勢: 三層揭露設計能有效防止無關歷史灌爆 context window, RRF 混合搜尋兼顧語意與精確符號名稱, `PreToolUse` 與 `smart_*` 也直接輔助程式碼檔案導覽.
- 劣勢: 中文與跨語系查詢在 FTS5 退回全表/索引 `LIKE` 掃描且受限於英文向量模型, 混合中英文筆記的語意命中率較弱 (`推論`, 未實際量化測試召回率); 超過 90 天的語意記憶預設不會在無日期搜尋中出現.
- 結論: 漸進式檢索與混合排序設計成熟, 英文程式開發場景極佳, 繁中情境需依賴明確關鍵字或調整 recency 視窗.

### Token 與額外 LLM 成本

- 證據:
  - `src/services/worker/ClaudeProvider.ts:1588` 與 `src/shared/SettingsDefaultsManager.ts:629,664`: `CLAUDE_MEM_CLAUDE_OBSERVATION_BATCH_SIZE` 與 `CLAUDE_MEM_OPENAI_COMPAT_OBSERVATION_BATCH_SIZE` 預設皆為 `'1'`, 即預設每個 `PostToolUse` 事件都觸發一次 observer 呼叫 (Codex 預設為 `'8'`).
  - `src/shared/observer-recycle.ts:22-35` 與 `src/shared/SettingsDefaultsManager.ts:709-713`: Observer 在單一 session 內維持有狀態長對話, 累積每個 tool call 直到超過 `CLAUDE_MEM_OBSERVER_MAX_CONVERSATION_CHARS` (`100,000` chars, 約 `25K` tokens) 才輪替新 generation; 原始碼註解引用 `#5023` 數據表示舊預設 `400,000` chars 時單次 observer turn 約耗 `100K tokens`, 調降為 `100,000` chars 後降至約 `26K tokens` (`未實測`於本機).
  - `src/shared/SettingsDefaultsManager.ts:573,679,716-717,734-738`: 預設 observer 模型為 `haiku` 並啟用 `CLAUDE_MEM_TIER_ROUTING_ENABLED: 'true'` (`simple: haiku`, `smart: sonnet`); `CLAUDE_MEM_OBSERVE_BARE_PROMPTS: 'false'` 將純 user prompt 附帶在下次 tool 事件上合併處理; `CLAUDE_MEM_MEDIA_INFERENCE_ENABLED: 'false'` 預設不把圖片送給 observer 計費.
  - `plugin/modes/code--chill.json:1-15`: 提供 `code--chill` 精簡模式, 指引 observer 對狀態檢查, 安裝套件, 常規重構輸出 `<skip_summary reason="noise" />` 減少噪音與紀錄量.
- 優勢: 主 agent 的 `SessionStart` 僅吸收 compact index, 且有 `bare prompts` 合併, `skip tools`, `subagent` 過濾與 `code--chill` 等多種節流開關.
- 劣勢: 背景 observer 的累積式對話架構代表長 session 仍會重複輸入大量歷史 token, 若頻繁呼叫 `Read`/`Grep`/`Bash` 而未開啟 `code--chill` 或提高 batch size, 會持續消耗 API 費用或 Claude 訂閱額度 (`five_hour` 預設 guard 上限 `0.95`, 見 `SettingsDefaultsManager.ts:668`).
- 結論: 省下了主對話視窗的 token 空間, 但付出了背景 observer 的額外運算成本, 建議視配額啟用 `code--chill` 或調高 batch size.

### 隱私與 Telemetry / 雲端預設

- 證據:
  - `src/utils/tag-stripping.ts:6-13,181,185-213` 與 `src/services/worker/validation/PrivacyCheckValidator.ts:21-50`: 支援 `<private>`, `<claude-mem-context>`, `<system-reminder>` 等標籤於 capture 入口進行線性剝除, 若整個 prompt 剝除後只剩空白則跳過整輪 observation 與 summary 生成.
  - `src/shared/SettingsDefaultsManager.ts:719-723` 與 `src/utils/redaction.ts:12-19`: 內建憑證自動遮罩 `CLAUDE_MEM_REDACT_ENABLED` 與 `CLAUDE_MEM_REDACT_GENERIC_ENABLED` **預設皆為 `'false'` (opt-in)**; 未開啟時, tool I/O 中未被 `<private>` 包住的 API key, Cookie 或密碼將原封不動進入本地 DB 並送往 observer model.
  - `src/services/telemetry/consent.ts:44-72,165-195` 與 `src/services/telemetry/common.ts:19-37,56-100`: 使用 `PostHog` (`https://us.i.posthog.com`), 權限判定最後一層為 `return { enabled: true, source: 'default' }` (**預設 opt-out**); 除非設定 `DO_NOT_TRACK`, `CLAUDE_MEM_TELEMETRY=0` 或執行 `npx claude-mem telemetry disable`, 否則會上報版本, OS, IDE, provider, `db_observation_count`, `db_size_mb` 及去路徑後的 `$exception` stack trace, 且 `telemetry.ts:86-94` 將 `disableGeoip` 設為 `false` 允許伺服器依 IP 推估國家/城市.
  - `src/npx-cli/commands/install.ts:1545-1565,2739-2754` 與 `src/shared/SettingsDefaultsManager.ts:606-610,786-796`: 互動式安裝 `promptProvider` 預設勾選 `initialValues: ['cmem']` 並引導瀏覽器登入 `cmem.ai` 使用 hosted observer (註解說明這是有意與 headless 預設 `'claude'` 分歧的商業導流設計); Cloud Sync (`CLAUDE_MEM_CLOUD_SYNC_HUB_URL`) 與 TeamBrain 預設為空 (opt-in).
- 優勢: 核心資料庫與向量索引預設在本機運行, Cloud Sync 為完全 opt-in, telemetry 程式碼有嚴格的白名單與路徑脫敏機制 (`scrub.ts` / `error-scrub.ts`), 不會上傳對話與觀察內文.
- 劣勢: 預設隱私姿態偏向寬鬆 (`telemetry` 預設開啟含 geoip, `secret redaction` 預設關閉), 且互動式安裝器刻意將 hosted `cmem` 設為首選; 此外所有未標記 `<private>` 的程式碼與 terminal 輸出都會透過 observer 傳給設定的 LLM API.
- 結論: 必須手動執行 `telemetry disable` 並開啟 `CLAUDE_MEM_REDACT_ENABLED=true`, 否則敏感憑證外洩給 observer model 與預設遙測上報都是明確風險.

### 整合方式與維運負擔

- 證據:
  - `plugin/hooks/hooks.json:6-184` 與 `src/npx-cli/commands/ide-detection.ts:62-220`: 對 Claude Code 深度整合 9 個 hook 事件點與 stdio MCP (`plugin/.mcp.json`), 同時為 Codex CLI, Cursor, OpenCode, Antigravity, Gemini, Windsurf, OpenClaw, Devin, Hermes, Pi 等近 20 種平台提供原生 hooks, plugin 或 MCP 適配.
  - `package.json:82-85`, `src/services/sync/ChromaMcpManager.ts:131-161` 與 `src/shared/SettingsDefaultsManager.ts:740-753`: 強制要求 Node.js (`^20.19.0 || >=22.12.0`), Bun (`bun:sqlite` 必要執行環境), 以及透過 `uvx` 執行鎖定版本的 Python `chroma-mcp==0.2.6` (`chromadb==1.5.9` + `onnxruntime>=1.20`). 程式碼內建複雜的 `uv` scratch 清理, breaker 與 writer lock 以應對 Python 相依崩潰與 NTFS/macOS 環境問題.
  - `src/shared/SettingsDefaultsManager.ts:598,619,845,916-923`: Worker 預設 `CLAUDE_MEM_IDLE_EXIT_SEC: '0'` 常駐不退出, 圖片擷取 (`CLAUDE_MEM_MEDIA_CAPTURE_ENABLED`) 與自動更新 (`CLAUDE_MEM_AUTO_UPDATE`) 預設開啟, 但自動 DB 備份 (`CLAUDE_MEM_BACKUP_ENABLED`) 預設關閉 (`'false'`), 資料庫無總容量上限.
  - 本機實測現況 (`2026-12-07`): 本機 `~/.claude-mem/claude-mem.db` 已達 `~283 MiB` (含 `4.0 MiB` WAL); 歷史上 `2026-11-17` 曾因找不到 Bun 而留下 `~/.claude-mem/CAPTURE_BROKEN` 記錄, 目前補齊 Bun `1.4.4` 與 `uv 0.10.9` 後 daemon 運作正常 (`observer-health.json` `consecutiveFailures: 0`).
- 優勢: 跨平台支援面極廣, Claude Code plugin 機制讓一般使用者幾乎零手動配置就能開始累積專案記憶, 且 worker 具備斷線重啟與自癒能力.
- 劣勢: 同時維護 `Node + Bun + Python uvx/Chroma` 三套 runtime 與兩個背景 daemon, 磁碟占用會隨使用時間持續放大, 且若同時安裝 [AgentMemory](agentmemory.md) 或 [MemPalace](mempalace.md) 的 hooks 會導致每個 tool call 被重複擷取兩次.
- 結論: 整合體驗成熟完整, 但系統重量級且維運相依多, 不適合與其他 auto-capture 工具疊加使用.

## 細節 (Details)

### 安裝與常用設定

```bash
# 透過 Claude Code plugin 安裝 (推薦於 Claude Code 內執行)
/plugin marketplace add thedotmack/claude-mem
/plugin install claude-mem

# 或透過 CLI 安裝與診斷 (純本機不走 cmem hosted 可帶 --provider)
npx claude-mem install --provider claude
npx claude-mem doctor
npx claude-mem telemetry disable
```

建議寫入 `~/.claude-mem/settings.json` 的安全與節流調校:

- `CLAUDE_MEM_MODE`: 改為 `code--chill` 或 `code--zh` 以減少噪音摘要
- `CLAUDE_MEM_REDACT_ENABLED`: 設為 `"true"` (視需求加 `"CLAUDE_MEM_REDACT_GENERIC_ENABLED": "true"`) 開啟憑證自動遮罩
- `CLAUDE_MEM_SKIP_SUBAGENT_OBSERVATIONS`: 重度使用 subagent 時設為 `"true"`, 或以 `CLAUDE_MEM_SKIP_AGENT_TYPES` 排除特定子代理
- `CLAUDE_MEM_SEARCH_RECENCY_DAYS`: 預設 `"90"`, 若需搜尋超過三個月的歷史記憶可設為 `"0"`
- `CLAUDE_MEM_CHROMA_ENABLED`: 設為 `"false"` 可停用 Python `chroma-mcp` sidecar, 退回純 SQLite FTS5/substring 檢索

### 本機現況 (`2026-12-07` 實測)

- **安裝狀態**: `已安裝並啟用` (`~/.claude/settings.json:65` `"claude-mem@thedotmack": true`, plugin cache 版本 `17.2.4`, 對應上游最新 release `v17.2.4`).
- **CLI 與 Runtime**: `/Users/shuk/Library/pnpm/bin/claude-mem` 與 `/Users/shuk/.local/bin/claude-mem` (`~88.6 MB`); Bun `1.4.4` (`/Users/shuk/.bun/bin/bun`), `uv` `0.10.9` (`/Users/shuk/.local/bin/uv`).
- **執行中程序**: `worker` PID `61027` 監聽 port `37701` (自 `2026-12-05T14:55:21Z` 持續運行), `chroma-mcp` PID `61489` (`~/.claude-mem/supervisor.json`).
- **本機設定與健康度**: `~/.claude-mem/settings.json` 設定 `CLAUDE_MEM_RUNTIME="worker"`, `CLAUDE_MEM_PROVIDER="claude"`, `CLAUDE_MEM_CLAUDE_AUTH_METHOD="gateway"`, `CLAUDE_MEM_MODEL="MiniMax-M2.7"`; `observer-health.json` 顯示 `consecutiveFailures: 0` (目錄內另存留 `2026-11-17` 尚未裝 Bun 時的舊檔 `CAPTURE_BROKEN`).
- **資料庫與遙測狀態**: `~/.claude-mem/claude-mem.db` 規模 `~283 MiB` (`296,853,504` bytes + `4.0 MiB` WAL); `~/.claude-mem/telemetry.json` 中 `decidedAt: ""` 顯示尚未關閉預設 telemetry.

### 注意事項

- 與 [AgentMemory](agentmemory.md), [MemPalace](mempalace.md) 的 auto-save hooks 高度重疊, 同一個 agent 環境切勿同時掛載兩套以上.
- `/learn-codebase` 可作為新 repo 冷啟動一次掃描建庫 (約 5 分鐘, 視 repo 大小而定).
- 若 `SessionStart` 出現逾時或無注入, 優先檢查 `~/.claude-mem/logs/` 與 `npx claude-mem doctor` 確認 Bun 與 `uvx` 路徑.

## 相關參考 (References)

- [MemPalace](mempalace.md) - Python local-first 逐字記憶宮殿, 零 LLM API 壓縮成本
- [AgentMemory](agentmemory.md) - 跨 agent 共用記憶 server, 具四層遺忘曲線與多代理租約協調
- [memsearch](memsearch.md) - Markdown-first session 記憶系統, Milvus 僅作為可重建 shadow index
- [GBrain](../gbrain.md) - Markdown/Obsidian + Postgres 個人與團隊知識圖譜大腦
- [thedotmack/claude-mem (GitHub)](https://github.com/thedotmack/claude-mem)
- [Claude-Mem 官方文件](https://docs.claude-mem.ai/)
- [v17.2.4 Release Notes](https://github.com/thedotmack/claude-mem/releases/tag/v17.2.4)
