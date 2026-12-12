# AgentMemory

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/rohitg00/agentmemory |
| Type | `project` |
| Author / License | Rohit Ghumare (`rohitg00`) / `Apache-2.0` |
| Stats | 30,796 stars, 2,753 forks, last commit 2026-12-07, latest release `v0.9.35` (2026-12-06) (2026-12-07 via GitHub API) |
| Noted | 2026-12-07 |
| Brief | 建構於 `iii-engine` 上的跨 coding agent 共用本機記憶 server, 透過 hooks, MCP 與 REST 捕捉並檢索 session 記憶 |

## 摘要 (Summary)

`AgentMemory` 是一套常駐本機的跨 agent 記憶 server (`iii-engine` + REST/MCP/Viewer), 用 hooks 自動捕捉 session 工具活動, 在 token budget 內以 hybrid search (BM25 + vector + graph) 與知識層級管理記憶. 最大優勢在於跨 harness 共用 (支援 Claude Code, Codex, Cursor, Pi, OpenClaw 等 20+ 工具), 內建多 agent 協調原語 (`memory_lease`, `memory_signal_send`), 嚴格的 secret scrubbing, 且預設關閉自動注入與 LLM 壓縮以防止 token 燃燒; 最大限制則是必須維運 `iii-engine` 常駐 daemon (3 個 port + Worker Compose 外部元件), 向量索引為 process 內線性掃描, 且多層 consolidation / graph 皆為 opt-in (需自付 LLM 費用).

與同類工具比較: [claude-mem](claude-mem.md) 主打 Claude Code 單機零維運的 LLM observer + progressive disclosure, 本機已安裝 `v17.2.4` 且與之 hook 重疊不可並存; [mempalace](mempalace.md) 走 Python 逐字儲存與記憶宮殿結構, 適合離線原文追溯與歷史 transcript 回填; [memsearch](memsearch.md) 以每日 `.md` 為單一真實來源並透過 Milvus 建立可重建索引, 支援 7 個平台共用; [gbrain](../gbrain.md) 則是 PGLite/Postgres 驅動的 Markdown 個人與公司知識庫 (`brain-first`), 非即時 tool-call 捕捉. 建議 `觀望`: 本機已跑 `claude-mem`, 單機尚無多 agent 即時共用同一套 `iii-engine` server 與租約協調的急迫需求, 待未來需要跨多個 coding CLI 共享即時記憶時再評估替換.

## 它是什麼 (What is it)

它不是單純的 Claude skill, 而是一套基於 `iii-engine` (`0.25.1`) 三原語 (Worker / Function / Trigger) 的本機常駐記憶系統 (`AGENTS.md:5-8`). 各 coding agent 透過 hooks, MCP (`@agentmemory/mcp`), 原生外掛 (Pi, OMP, OpenClaw, Hermes) 或 REST API 連往同一個本機 daemon, 共用同一份記憶儲存與即時 Viewer (`http://localhost:3113`). 專案另附帶 17 個 skills (`npx skills add rohitg00/agentmemory`), 用於引導 agent 何時主動讀寫記憶.

| 元件 | 技術實作與職責 |
| --- | --- |
| Runtime | `iii-engine` (`0.25.1`) + Worker Compose (`state` `0.22.22`, `http` `0.22.8`), 佔用 WebSocket `49134`, REST `3111`, Viewer `3113` |
| Capture Pipeline | `PostToolUse` 等 hooks 透過穩定 `eventId` 寫入 capture inbox (server 離線時進本機 spool), 經 `privacy` scrubbing 後索引 |
| Search Engine | 記憶體內 BM25 (`SearchIndex`, 可選 `jieba`/`tiny-segmenter` CJK 分詞) + 線性 cosine 向量索引 + 圖譜遍歷, 以 RRF 融合 |
| Memory Tiers | Raw Observation -> Compressed Observation -> `Memory` (pattern/architecture 等) -> `SemanticMemory` / `ProceduralMemory` / `Lesson` |
| Multi-Agent & Ops | 支援 `AGENT_ID` 範圍隔離/共享, `memory_lease` 排他租約, `memory_signal_*` 訊息, 與內建 Live Viewer / Session Replay |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 檢索與記憶生命週期 | Keyless 預設有 CJK 支援的 BM25; 開啟 LLM 後具 4 層 consolidation, 衰減強化與自動矛盾/TTL 淘汰 | Vector index 為記憶體內線性掃描; 多層壓縮與圖譜預設關閉; 公開 benchmark 僅測 BM25 單元件 | 機制完整但預設能力保守 |
| Token 成本與注入控制 | `0.8.8`/`0.8.10` 後預設關閉背景 LLM 壓縮與 hook 自動注入; 支援 `TOKEN_BUDGET` 與 `compact` 裁剪 | 開啟注入時 `SessionStart` 僅按時間載入 summary/lessons 而非語意檢索; 預設暴露 54 個 MCP tool schema 佔 context | 預設極省 token, 開啟後需調校 |
| 隱私與秘密過濾 | Write proxy 自動過濾 14 類憑證與 `<private>` 標籤; 非 loopback 禁止明文 `http://` 傳送 secret; Viewer 防 DNS rebinding | `<= 8000` 字元 JSON tool output 在 hook 端未先 scrub 即送 server; 開啟雲端 LLM/embedding 仍會外送內容 | 邊界防護在同類工具中屬上乘 |
| 跨 Agent 整合與維運負擔 | 覆蓋 20+ CLI/IDE, 提供統一 `connect` CLI, Live Viewer 與多 agent 租約/訊號原語 | 強制綁定 `iii-engine` 與 Worker Compose 下載, 佔用 3 個 port; 與 `claude-mem` hooks 衝突不可共掛 | 跨工具整合強, 但單機維運過重 |

### 檢索與記憶生命週期

- 證據:
  - `src/state/hybrid-search.ts:24-27,52-56,227-249,276-322`: 預設權重 `bm25Weight=0.4`, `vectorWeight=0.6`, `graphWeight=0.3`, RRF 常數 `RRF_K=60` 並對多流同時命中給予 `AGREEMENT_BONUS=0.05` 加成; graph 檢索受 `GRAPH_BUDGET_MS=500` 硬性上限保護 (可調 `100`-`10000` ms), 超時即 cancel 並退回 BM25 + vector.
  - `src/state/search-index.ts:5,33-34` 與 `src/state/cjk-segmenter.ts:46-89`: BM25 (`k1=1.2`, `b=0.75`) 透過 optional dependencies `@node-rs/jieba` 與 `tiny-segmenter` 支援中日文分詞.
  - `src/state/vector-index.ts:36-38,99-130`: `VectorIndex` 將向量全數存於 process 記憶體 `Map`, 以迴圈逐一計算 `cosineSimilarity`.
  - `src/providers/embedding/local.ts:8-44`: 設 `EMBEDDING_PROVIDER=local` 時透過 `@huggingface/transformers` 載入 `Xenova/all-MiniLM-L6-v2` (`dtype: "q8"`, 384 維).
  - `src/functions/consolidation-pipeline.ts:27-55,135-357`: `mem::consolidate-pipeline` 依序執行 `semantic` (需 `>= 5` 份 summary), `reflect`, `procedural` (依 `patternFrequency` 抽工作流), 與 `decay` (預設超過 `30` 天未存取, 依 `strength * Math.pow(0.9, decayPeriods)` 衰減至下限 `0.1`, 讀取時由 `src/functions/access-tracker.ts:54-91` 重設 `lastAccessedAt`).
  - `src/functions/auto-forget.ts:47-188` 與 `src/functions/evict.ts:32-37`: `auto-forget` 刪除過期 `forgetAfter`, 用 Jaccard `> 0.9` 標記矛盾舊記憶 `isLatest=false`, 清除超過 `180` 天且 `importance <= 2` 的低分 observation; `evict` 預設清理超過 `30` 天 stale session, `90` 天 `importance <= 3` observation, 單一專案上限 `10_000` 筆.
  - `docs/benchmarks/2026-10-28-retrieval-evaluation.md:3,7-27`: LongMemEval-S `84.7%` strict recall-all@5 與 `96.2%` any-hit@5 (2026-10-28 via repo benchmark doc) 僅單獨測 `SearchIndex` (BM25 元件), 未涵蓋 daemon/hooks/壓縮/向量/graph; Multi-session 僅 `71.1%` (`86/121`), 且在 `coding-agent-life-v1` (15 題) 上 BM25 (`93.3%`) 低於 grep baseline (`100%`).
- 優勢: Keyless 模式下開箱即有支援 CJK 分詞的 BM25; 完整開啟 LLM 後, 從原始 observation 合成 `Memory`, 跨 session 提煉 `SemanticMemory`/`ProceduralMemory` 到 Ebbinghaus 衰減與矛盾淘汰的 lifecycle 設計在原始碼層級相當嚴謹.
- 劣勢: `VectorIndex` 沒有 ANN/HNSW, 大量記憶時線性掃描與全量載入記憶體會隨規模成長 (`未實測`實際延遲曲線); 預設狀態下 `CONSOLIDATION_ENABLED` 與 `GRAPH_EXTRACTION_ENABLED` 皆為關閉 (`src/config.ts:603-605,625-632`), 未接 LLM 前只剩合成摘要與 BM25.
- 結論: 檢索與記憶演化邏輯紮實, 但不要誤把單純 BM25 component benchmark 當成完整系統的端到端成績, 且語意/圖譜能力高度依賴額外開關與算力.

### Token 成本與注入控制

- 證據:
  - `src/config.ts:634-655`: `AGENTMEMORY_AUTO_COMPRESS` (自 `0.8.8` 起) 與 `AGENTMEMORY_INJECT_CONTEXT` (自 `0.8.10` 起) 預設皆為 `false`. 未開 `AUTO_COMPRESS` 時走 `buildSyntheticCompression` (`src/functions/compress-synthetic.ts:85-100`) 零 LLM 成本建索引; 未開 `INJECT_CONTEXT` 時 `src/hooks/session-start.ts:89-98` 只送 telemetry 不印 stdout, `src/hooks/pre-tool-use.ts:44` 直接提早結束避免每次工具呼叫都灌入脈絡.
  - `src/config.ts:216-249,141-159`: 即使環境中有 API key, 若未明設 `AGENTMEMORY_LLM_PROVIDER`, `resolveLlmChoice` 仍回傳 `noop` 不會偷燒錢; 若選用高價模型 (如 `sonnet`/`opus`/`gpt-4o`) 會印出成本警告 (註記 `claude-sonnet-4` 約 `$5/35h` vs `deepseek-v4-pro` 約 `$0.46/35h`, `未實測`).
  - `src/functions/context.ts:27-29,71-296` 與 `src/triggers/api.ts:1239-1249`: 開啟注入後, `/agentmemory/session/start` 呼叫 `mem::context`, 載入 `pinnedSlots`, `ProjectProfile`, top 10 `Lessons` 與最近 10 個 `SessionSummary` (無 summary 則取 top 5 `importance >= 5` observation), 依 recency 排序並塞入 `TOKEN_BUDGET` (預設 `2000` tokens, `src/config.ts:368`); 估算採字元數 `/ 3` (`未實測`中英混雜誤差). Note: `SessionStart` 並不跑 hybrid search.
  - `src/functions/recall-response.ts:3-27,50-160`: 主動查詢支援 `full` / `compact` / `narrative` 格式與 `token_budget`, 超額時以 `fitText` 二分裁切並附 `truncated` 與 `excluded_results` 供漸進展開.
  - `src/mcp/tools-registry.ts:1079-1120` 與 `.env.example:182`: 預設暴露全數 `54` 個 MCP tools, 僅設 `AGENTMEMORY_TOOLS=core` 時縮成 `9` 個 `ESSENTIAL_TOOLS` (註: `.env.example:182` 與程式註解仍舊寫為 `8 tools`, 與實際 `ESSENTIAL_TOOLS` 的 9 個不符).
- 優勢: 吸取早期版本燒光額度的教訓 (`src/config.ts:648-650`), 目前預設極度保守, zero-LLM 路徑下不會在背景或每次 tool turn 偷耗 token, 且有 `compact` + `token_budget` 嚴格控管 recall 輸出.
- 劣勢: 預設關閉自動注入後變成 "純被動被查", 需靠 17 個 skills 提醒 agent 主動呼叫 MCP; 若未設 `AGENTMEMORY_TOOLS=core`, 一口氣暴露 54 個 tool definitions 本身就會佔據可觀的 system prompt token (`未實測`具體 schema tokens).
- 結論: Token 防呆機制是近期版本的一大亮點, 但開箱預設偏向 "安全不花錢", 需要依賴 skills 或手動調參數才能發揮完整記憶召回效用.

### 隱私與秘密過濾

- 證據:
  - `src/functions/privacy.ts:3-65,98-141`: `stripPrivateData` 支援巢狀 `<private>...</private>` 遮罩 (`[REDACTED]`), PEM 私鑰區塊, URL 內嵌帳密 (`user:pass@`), 及 14 條主流 token/key 正則 (Bearer, `sk-proj-`, `sk-ant-`, `gh[pus]_`, `github_pat_`, `xoxb-`, `AKIA`, `AIza`, JWT `eyJ...`, `npm_`, `glpat-`, `dop_v1_` 等); `withWriteScrubbing` 以 Proxy 包裹 `sdk.registerFunction`, 強制對 `SCRUBBED_WRITE_FUNCTIONS` 清單內 21 個寫入函式做遞迴遮罩.
  - `src/hooks/_capture-filter.ts:3-8,45-56,110-141`: 預設排除 `memory_*`, `toolsearch`, `listmcpresources`, `fetchmcpresource`; 超過 `8000` 字元截斷時會以 `redactSecretKeys` 按 key 名 (`apikey`, `secret`, `token`, `password`, `auth`) 遮罩, 但**未超過 `8000` 字元的物件在第 `137-138` 行直接原樣回傳**, 未在 hook 端先 scrub.
  - `src/secret-store.ts:97-143` 與 `src/hooks/_endpoint.ts:39-59`: 用戶端拒絕透過非 loopback 的明文 `http://` 傳送 `AGENTMEMORY_SECRET` (`InsecureSecretTransportError`), 遠端連線強制 `https://`.
  - `src/triggers/api.ts:612-632` 與 `src/viewer/server.ts:49-142`: REST 掛載 `middleware::api-auth` (CORS Origin + `application/json` + HMAC `timingSafeCompare` Bearer 驗證); Viewer 預設只綁 `127.0.0.1`, 實作 Host header allowlist 擋 DNS rebinding 與 nonce CSP (`src/auth.ts:16-30`).
- 優勢: 相較只靠 `<private>` 標籤的 `claude-mem`, `AgentMemory` 在 server 寫入邊界與傳輸層的安全防護完整得多, 尤其遠端 HTTP 防洩漏與 Viewer DNS rebinding 防護皆有寫進核心路徑.
- 劣勢: 原始 tool input/output 在 `<= 8000` 字元時未於 hook 本地先脫敏就 POST 給 daemon (`src/hooks/_capture-filter.ts:135-139`), 若連遠端 server 須依賴 HTTPS 與 server 端 `withWriteScrubbing` 把關; 此外開啟雲端 LLM/embedding 後, 脫敏後的工作脈絡仍會送出本機 (`src/config.ts:280-282`).
- 結論: 秘密防護與本機 API 邊界設計嚴謹, 在 key/token 意外入庫風險上顯著優於同類工具.

### 跨 Agent 整合與維運負擔

- 證據:
  - `src/cli/connect/` (涵蓋 `claude-code`, `codex`, `cursor`, `copilot-cli`, `gemini-cli`, `opencode`, `dsh`, `hermes`, `openclaw`, `pi`, `omp`, `antigravity-cli` 等 20+ 目標) 與 `src/cli.ts:3894-3909`: 統一提供 `init`, `connect`, `status`, `console`, `doctor`, `demo`, `stop`, `remove`, `mcp`, `capture`, `compression`, `graph-index` 子指令.
  - `src/functions/leases.ts:12-200`, `src/functions/signals.ts:8-117`, `src/config.ts:550-573`: 內建多 agent 排他租約 (`memory_lease`, 預設 TTL 10 分鐘/上限 60 分鐘), thread 化 agent 間訊息 (`memory_signal_send`/`read`), `memory_action_*` 任務相依與 `AGENT_ID` + `AGENTMEMORY_AGENT_SCOPE=shared|isolated` 隔離機制.
  - `src/mcp/standalone.ts:29-78` 與 `packages/mcp/bin.mjs:1-11`: `@agentmemory/mcp` 僅為代理 shim, 連不上本機 server 時降級成只有 `7` 個 `IMPLEMENTED_TOOLS` 的本機檔 (`~/.agentmemory/standalone.json`).
  - `src/cli/engine-install.ts:17-36`, `src/cli/compose-project.ts:20-23`, `src/cli/compose-control.ts:18-52`, `src/config.ts:338-346`: 底層綁定 `iii-engine` (`0.25.1`) 與 Worker Compose (`state` `0.22.22`, `http` `0.22.8`), 預設佔用 `3111` (REST), `3113` (Viewer), `49134` (iii-engine WebSocket), 初次安裝需從外部下載 `iii` binary 與 worker 套件 (`api.workers.iii.dev`); 預設檔案型 KV (`state_store.db`, `save_interval_ms=2000`), 若選 Redis (`AGENTMEMORY_STATE_BACKEND=redis`) 需另管資料庫.
- 優勢: 跨 agent 整合廣度與協作原語是目前 session memory 工具中最完整的, 單機同時混用多種 coding CLI 時不需各養一套資料庫, Live Viewer + Session Replay 也便於人工除錯.
- 劣勢: 為了解決多 client 共用而引入 `iii-engine` + Worker Compose 多行程架構, 比 `claude-mem` (Bun worker + SQLite) 或 `mempalace` (單一 Python CLI) 重得多; 且與本機已裝的 `claude-mem` 同樣掛載 `SessionStart`/`PostToolUse`/`Stop` hooks (`plugin/hooks.json:3-65`), 同時啟用會造成雙重捕捉.
- 結論: 適合重度多 harness 協作與需要集中觀測的工作流; 對以單一主力 coding agent 為主的環境而言, 維運成本明顯高於收益.

## 細節 (Details)

- **安裝與啟動**: 需 Node.js `>= 20.0.0` (`package.json:135-137`), 建議用 `npx -y @agentmemory/agentmemory@latest` 跑互動設定並啟動 daemon, 再用 `npx skills add rohitg00/agentmemory -y` 裝 17 個 skills 與 `agentmemory connect <agent>` 掛接其他工具.
- **資料與設定路徑**: macOS 預設資料目錄為 `~/Library/Application Support/agentmemory` (可用 `--data-dir` 或 `AGENTMEMORY_DATA_DIR` 覆寫, `src/cli-data-dir.ts:57-58`), 設定在 `~/.agentmemory/.env`, API secret 在 `~/.agentmemory/secret`; 多開可用 `--instance 1` 切換至 port `3211`/`3213`.
- **關鍵環境變數**:
  - `AGENTMEMORY_TOOLS=core`: 將 MCP tools 從 54 個縮減為 9 個核心工具.
  - `EMBEDDING_PROVIDER=local`: 啟用本機 `Xenova/all-MiniLM-L6-v2` 向量搜尋 (首次需下載模型).
  - `AGENTMEMORY_LLM_PROVIDER`, `AGENTMEMORY_AUTO_COMPRESS=true`, `CONSOLIDATION_ENABLED=true`, `GRAPH_EXTRACTION_ENABLED=true`: 分別顯式開啟 LLM 壓縮, 4 層整合與知識圖譜.
  - `AGENTMEMORY_INJECT_CONTEXT=true`: 開啟 `SessionStart` / `PreToolUse` 自動注入 (預設關閉).
- **本機現況**: `未安裝` (`which agentmemory` 無輸出; 2026-12-07 實測).
- **版本與規格小差異**: `AGENTS.md:113` 與 `src/mcp/tools-registry.ts:1079-1089` 確認 `core` 模式為 `9` 個 tools, 而 `.env.example:182` 與 `tools-registry.ts:1111` 註解仍標為 `8 tools`; 同理 `plugin/skills/` 扣掉 `_shared` 共 `17` 個對外 skill.

## 相關參考 (References)

- [claude-mem](claude-mem.md): 本機已安裝的 Claude Code 自動 session 記憶 plugin (不可與 AgentMemory 共掛 hooks)
- [mempalace](mempalace.md): 逐字儲存與記憶宮殿結構的純離線 Python MCP 記憶庫
- [memsearch](memsearch.md): Zilliz 出品的 Markdown-first session 記憶與 Milvus 語意檢索引擎
- [gbrain](../gbrain.md): PGLite/Postgres 驅動的個人與公司 Markdown 知識庫
- [rohitg00/agentmemory](https://github.com/rohitg00/agentmemory)
- [Retrieval evaluation, 2026-10-28](https://github.com/rohitg00/agentmemory/blob/main/docs/benchmarks/2026-10-28-retrieval-evaluation.md)
- [INSTALL_FOR_AGENTS.md](https://github.com/rohitg00/agentmemory/blob/main/INSTALL_FOR_AGENTS.md)
