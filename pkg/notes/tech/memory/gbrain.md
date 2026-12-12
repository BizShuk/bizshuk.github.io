# GBrain

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/garrytan/gbrain |
| Type | `project` |
| Author / License | Garry Tan / MIT |
| Stats | 33,998 stars, 5,092 forks, 426 open issues, last push `2026-12-07T03:47:59Z`, latest release `v0.60.809.0` (`2026-12-05`), `master` `VERSION` `0.60.814.0` (2026-12-07 via GitHub API & source) |
| Noted | 2026-12-07 |
| Brief | 以 Plain Markdown + Postgres/PGLite + Typed Knowledge Graph 為核心的個人與團隊跨 Agent 共享知識庫 (`CLI` + `MCP server` + 背景維護) |

## 摘要 (Summary)

GBrain 定位為`個人與公司知識庫 (brain-first)`, 建議目前對本機採用維持`觀望`. 與專注捕捉單機 coding 過程的 session memory 工具 ([Claude-Mem](session/claude-mem.md), [AgentMemory](session/agentmemory.md), [MemPalace](session/mempalace.md), [memsearch](session/memsearch.md)) 及解析程式碼 AST 的結構圖譜 ([CodeGraph](codegraph.md)) 不同, GBrain 以 Markdown 筆記, 會議紀錄, `[[wikilinks]]` 關係邊與引用合成回答為核心, 不依賴 LLM 即可完成 keyless 關鍵字檢索與圖譜抽出. 最大優勢是資料主權留在本地 Markdown 與可控的 Postgres/PGLite, 且針對 CJK 實作了獨立詞頻與位置加權檢索並附帶嚴格的 write gate 與權限分層. 最大限制是系統極度龐雜且處於高頻更迭的 `0.60.x` 版本, 本機 PGLite 受限單一寫入鎖易與背景 server 互斥, 且預設整合會寫入全域 agent 指引與每輪 hook. 若僅需 coding session 延續或程式碼結構導覽已有更輕量的現成方案, 建議僅在需要跨 agent 查閱大型個人知識庫時才於隔離環境試用.

## 它是什麼 (What is it)

GBrain 由 Y Combinator CEO Garry Tan 開發, 解決多個 AI agent (Claude Code, Codex, Cursor, OpenClaw, Hermes) 之間無法共享同一份可追溯決策, 人脈與筆記記憶的問題. 它不是單純的 Claude skill, 而是一套以 TypeScript / Bun 撰寫的完整平台, 包含 CLI, stdio/HTTP `MCP server`, 排程維護引擎, 以及多套 agent plugin/skills.

| 元件 | 核心機制 |
| --- | --- |
| Storage Engine | 預設嵌入式 WASM Postgres (`PGLiteEngine`), 支援無縫升級外部 `PostgresEngine` (`pgvector` + `pg_trgm` + RLS); 另有實驗性 `RustEngine` (預設關閉) |
| Hybrid Search | 結合 `tsvector` / CJK `LIKE` 詞頻, `pgvector` HNSW 向量, title 與 relational 圖譜多路召回, 經 RRF (`k=60`) 融合後以 `0.7*norm_rrf + 0.3*cosine` 重排, 再由 cross-encoder reranker 精排 |
| Knowledge Graph | 以純正規與語法規則 (zero-LLM) 解析 `[[wikilinks]]` 與 frontmatter 產出 typed edges (`founded`, `invested_in`, `advises`, `works_at`, `attended`, `mentions` 等) 與時序狀態 |
| Synthesis (`think`) | 平行執行 hybrid 搜尋, takes 關鍵字/向量與 2-hop 圖譜走訪後, 透過 LLM 合成帶 `[slug]` 引用的回答與資訊缺口 (gap analysis) |
| Maintenance | 分為零模型免費維護 (`gbrain maintain --safe`) 與包含 LLM 萃取/摘要/歸納的夜間循環 (`gbrain dream` / `gbrain autopilot`) |
| MCP & Skills | 透過 `OPERATION_MANIFEST` 暴露 231 個操作 (`verbs` / `core` / `starter` / `full` 四層權限面), 並附帶 77 個 curated skills |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 檢索與知識圖譜品質 | 明確解決 CJK 分詞盲區, RRF 融合與圖譜邊推導皆可離線零 LLM 運行 | `balanced` / `tokenmax` 預設依賴外部 reranker, 且跨檔程式呼叫圖譜能力較 [CodeGraph](codegraph.md) 簡略 | 知識筆記檢索強, 程式碼圖譜僅作輔助 |
| Token 與運算/主機成本 | Keyless 模式零 API 費; `think` 與 `maintain` 具備明確字元預算與每日美元上限 | 開啟 `think`, `tokenmax` 與完整 `dream` cycle 會密集呼叫 `Opus`/`Sonnet`/`Haiku` 與 `Voyage` | 成本完全取決於啟用的模式與背景 phase |
| 隱私與資料外流 | 遙測預設關閉且本版未部署 endpoint; 具 blocking `write_gate` 防範提示詞注入 | 開啟 embedding 後會傳送筆記內容 (含預設為個人腦開啟的本機 session archive) 至外部 provider | 離線純本地安全, 連雲端 key 後需注意外流面 |
| 整合與維運負擔 | 提供可逆 receipt 機制, `hook-launcher` 隔離 cwd `.env` 污染, 並可匯出回 Markdown | 4,483 支 TS 檔極度龐大; PGLite 單寫入鎖易生 `pglite_busy`; `setup` 會修改 `~/.claude/CLAUDE.md` | 維運複雜度遠高於同類工具, 與現有 `cc-plugin` 有衝突風險 |

### 檢索與知識圖譜品質

- 證據: `src/core/search/hybrid.ts:62-63,1140-1185` 實作 RRF (`RRF_K = 60`, `COMPILED_TRUTH_BOOST = 2.0`), 無 embedding key 時自動退回 `searchWithoutEmbeddings`; `src/core/search/cosine-rescore.ts:122` 以 `0.7 * normRrf + 0.3 * cosine` 混合重排; `src/core/search/cjk-keyword-sql.ts:4-14,120-149` 針對 Postgres `english` FTS 無法分詞中日韓文字的問題, 實作逐詞 `LIKE` 搭配出現次數與位置加權; `src/core/link-extraction.ts:1476-1533` 透過純規則與角色先驗推導邊型別, 不經 LLM; `src/core/search/mode.ts:491-680` 定義三種模式 (`conservative`, `balanced`, `tokenmax`).
- 優勢: 中文筆記不會像傳統英文 FTS 工具一樣召回率歸零, 且在無任何 API key 下仍保有 `keyword` + `title` + `typed graph` 的完整檢索路徑. 圖譜抽取為確定性邏輯, 不會因模型幻覺亂建關係邊.
- 劣勢: `balanced` (預設導向) 與 `tokenmax` 皆預設開啟 `reranker_enabled: true` (`voyage:rerank-3-lite`) 與圖譜擴展 (`src/core/search/mode.ts:571-619`), 若未設定 `VOYAGE_API_KEY` 將退化為純 RRF 或關鍵字搜尋. 雖內建 `code-def` / `code-callers` 等程式碼查詢 (`src/commands/code-def.ts:47-80`), 但主要是以 tree-sitter chunk metadata 做欄位查詢, 缺少 [CodeGraph](codegraph.md) 針對 20+ 框架的跨檔解析深度 (`推論`).
- 結論: 作為個人/團隊 Markdown 知識庫檢索架構極為紮實, 但不建議用來取代專門的程式碼結構索引器.

### Token 與運算/主機成本

- 證據: `src/core/ai/defaults.ts:15-19` 預設向量與重排模型為 `voyage:voyage-4` (1024 維) 與 `voyage:rerank-3-lite`; `src/core/ai/gateway.ts:135-136` 預設擴展與對話模型為 `anthropic:claude-haiku-5-5` 與 `anthropic:claude-sonnet-5-5`; `src/core/think/index.ts:695-696` `gbrain think` 預設使用 `deep` tier (`opus` fallback); `src/core/think/pages-budget.ts:22-29` 限制 `<pages>` 總渲染預算預設為 `12,000` 字元 (單頁上限 `2,400`, 下限 `600`); `src/core/maintenance/run.ts:10,45` 限制無人值守背景 embedding 每日上限 `maintenance.embed_daily_usd` 預設 `$1` (未實測實際帳單); `docs/ENGINES.md:49-52` 指出 PGLite 受限 WASM `2 GiB` 記憶體上限, HNSW 索引約在 `200K` chunks (約 `30K` 頁筆記) 觸發預警, `300K` chunks 拒絕建置.
- 優勢: 透過 `conservative` (`tokenBudget: 4000`, 無 reranker) 到 `tokenmax` (`tokenBudget: undefined`, `searchLimit: 50`) 分級與 `think` 的字元截斷預算, 可避免一次塞爆 agent context window. 日常免費維護 (`gbrain maintain --safe`) 明確將 `embed`, `propose_takes`, `chronicle` 等付費 phase 隔離在 `gbrain dream` 之外 (`src/core/cycle/phase-table.ts:33-68`).
- 劣勢: 若未將 MCP tool surface 限縮在 `verbs` (7 個動詞) 或 `core` (25 個工具, `<5K` tokens schema, 見 `src/mcp/surface.ts:75-89`), 預設 `full` surface 會載入 `OPERATION_MANIFEST` 中高達 `231` 個操作定義, 對每次對話的 system/tool schema token 消耗極高 (`推論`, 具體 token 數未實測). 此外 `PGLite` 在本機累積超過 ~20 萬 chunks 後必須遷移至獨立 `Postgres` 實例 (`docs/ENGINES.md:52`).
- 結論: Keyless 與 `--safe` 模式零花費; 一旦啟用 `think` (`Opus`), `tokenmax` 與完整 `dream` cycle, 模型費用與本機記憶體需求會顯著上升.

### 隱私與資料外流

- 證據: `src/core/telemetry/client.ts:4-21` 與 `src/core/telemetry/endpoint.ts:2-18` 顯示 telemetry 預設為 `off` 採 opt-in, 且目前釋出版本內建端點回傳 `null` (除非手動設定 `GBRAIN_TELEMETRY_URL`), 無資料傳出; `src/core/write-gate.ts:6-24,51` 實作零 LLM 的確定性 `write_gate`, 依寫入信任層級 (`external_untrusted`, `agent_written`) 掃描並標記或隔離可疑注入內容; `src/core/transcripts/archive-default.ts:4-61` 規定 `transcripts.archive.enabled` 未設定時, 只要判斷為個人腦 (`audience === 'personal'`) 即預設自動開啟本機對話歸檔; `src/core/facts/writeback-config.ts:2,31` 則將自動抽取寫回 (`memory.auto_writeback`) 預設設為 `off`; `README.md:190` 明示設定 embedding 或 chat key 後, 包含對話歸檔在內的索引文字都會送往該 AI provider.
- 優勢: 徹底遵循"預設不發送遙測", 遠端不實作自動對話側錄 (remote caller 強制關閉 archive), 並具備明確的 trust-tier 與秘密遮罩機制 (`src/commands/serve-http.ts` 亦為遠端 HTTP MCP 提供 OAuth 2.1 與 scope 控管).
- 劣勢: 對個人電腦上的 `personal` brain 而言, 即使未主動匯入, 本機 session transcript 歸檔 (`archive`) 仍會在未明確關閉時自動納入索引; 若同時開啟了雲端 embedding (如 `Voyage` / `OpenAI`), 過去的對話內容就會連帶上傳至該向量服務商.
- 結論: 純離線 keyless 部署幾乎無外流風險; 若結合雲端 API 使用, 建議明確執行 `gbrain transcripts archive off` 關閉自動對話歸檔以縮小外流範圍.

### 整合與維運負擔

- 證據: `src/` 目錄下包含 `4,483` 支 `.ts` 檔案與 `3,910` 行的 `src/schema.sql`; `src/core/pglite-lock.ts:36-56` 與 `docs/ENGINES.md:80-83` 指出 PGLite 為單行程鎖定 (`<data-dir>.gbrain-owner.lock`), 當 `gbrain serve` 運行時, 執行 `access` / `sources` / `auth` 等管理指令會報 `pglite_busy` (`live_serve`) 拒絕; `src/commands/setup.ts:1098-1103` 透過 `syncBrainFirst` 呼叫 `src/core/setup/brain-first.ts:305-308`, 預設將 `<!-- gbrain:brain-first:begin -->` 指引區塊寫入 `~/.claude/CLAUDE.md` (Claude Code user instructions), 並於 `UserPromptSubmit` hook 加入每輪提醒 (`src/core/setup/brain-first.ts:88-101`); `SECURITY.md:62-119` 實作了 `gbrain-hook` wrapper 與 `--no-compile-autoload-bunfig`, 以防在不可信 repo 目錄啟動時載入惡意 `.env` 或 `bunfig.toml`.
- 優勢: 團隊對工程安全性與冪等性考究極深, 所有 setup 寫入皆有 SHA-256 receipt 記錄可 `--remove` 完整復原, 並提供 `--dry-run` 預覽與 `gbrain doctor` 健康診斷, 且考量了不信任工作目錄下的 Bun/Git 安全邊界.
- 劣勢: 版本發佈頻率極高 (`v0.60.809.0` 至 `master` `0.60.814.0` 短期內持續劇烈變動), 代碼庫極其龐雜 (含 Minions job queue, System One decide, Apple Contacts helper, OpenClaw/Hermes 轉接層等非核心功能). 對本 workspace 而言, `gbrain setup claude-code` 直接修改 `~/.claude/CLAUDE.md` 與 `~/.claude.json` / `settings.json` 的行為會與 `cc-plugin` 管理的設定檔衝突或被覆蓋, 且與現有已安裝的 [Claude-Mem](session/claude-mem.md) 共用 hooks 須特別避開自動寫回重疊.
- 結論: 工程完備度高但體積與變更速度沉重, 單人開發者僅為輕量筆記使用時維運成本偏高.

## 細節 (Details)

### 安裝與快速體驗指令

```bash
# 1. 安裝 (需 Bun >= 1.4.4; 切勿使用 npm install -g gbrain, npm 上的同名套件為無關 GPU 函式庫)
bun install -g github:garrytan/gbrain#stable

# 2. 預覽設定變更 (不實際寫入 ~/.claude/CLAUDE.md 與 hooks)
gbrain setup claude-code --dry-run

# 3. 若要避免修改 CLAUDE.md, 可帶入 --no-instructions 並指定精簡 tool surface
gbrain init --pglite --no-embedding
gbrain import ~/Documents/notes --no-embed
gbrain serve --surface core --advertise core
```

### 規模與本機現況

- **本機現況**: `gbrain` `未安裝` (`which gbrain` 無結果); `bun` 已安裝於 `/Users/shuk/.bun/bin/bun`, 版本為 `1.4.4` (剛好符合 `package.json:281` 的 `>=1.4.4` 門檻).
- **MCP Surface 規模**: `full` 共 231 個操作; `starter` 約 20+ 個日常操作; `core` 固定 25 個純記憶操作; `verbs` 僅 7 個凍結動詞 (`src/mcp/surface.ts:1-132`).
- **資料庫規模天花板**: 單機 `PGLite` 建議上限約 `200K` chunks (~30K 頁一般筆記), 超過後需 `gbrain migrate --to postgres` 轉往獨立 Postgres (`docs/ENGINES.md:49-54`).
- **注意事項**: 本機已安裝 [Claude-Mem](session/claude-mem.md) (`17.2.4`), 且 `~/.claude` 設定由 `cc-plugin` 控管; 若未來測試 GBrain, 應避免直接執行無旗標的 `gbrain setup claude-code`, 改以獨立 `GBRAIN_HOME` 目錄搭配 `--no-instructions` 及純手動 MCP 註冊測試.

## 相關參考 (References)

- [Claude-Mem](session/claude-mem.md) — 本機已安裝的自動 session observation 記憶 plugin
- [AgentMemory](session/agentmemory.md) — 跨 agent 共用 session 記憶 server
- [MemPalace](session/mempalace.md) — 逐字儲存對話的離線記憶宮殿
- [memsearch](session/memsearch.md) — Zilliz 出品的 Markdown-first session 記憶與 Milvus 索引
- [CodeGraph](codegraph.md) — 專注跨檔 symbol 與呼叫鏈的程式碼結構圖譜
- [MarkTechPost GBrain 實作教學](GBrain%20Self-Wiring%20Memory%20Layer%20Tutorial%20%28MarkTechPost%29.md) — `v0.38.2.0` 動手建庫與 CLI 實測教學筆記
- [GBrain GitHub Repository](https://github.com/garrytan/gbrain)
- [GBrain Engines 文件](https://github.com/garrytan/gbrain/blob/master/docs/ENGINES.md)
- [GBrain Security 模型](https://github.com/garrytan/gbrain/blob/master/SECURITY.md)
