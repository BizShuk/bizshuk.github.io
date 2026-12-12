# MemPalace

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/MemPalace/mempalace |
| Type | `project` |
| Author / License | `milla-jovovich` / `MIT` (`pyproject.toml:7-9`) |
| Stats | 60,854 stars, 7,687 forks, last commit `2026-12-06T20:08:05Z`, latest release `v3.12.0` (`2026-11-12`) (2026-12-07 via GitHub API) |
| Noted | 2026-12-07 |
| Brief | 以記憶宮殿階層與逐字儲存為核心的 local-first AI 記憶系統 (`Python` CLI + `MCP` server + `SQLite` temporal knowledge graph), 主打零 LLM 摘要與免 API key 的語意召回. |

## 摘要 (Summary)

MemPalace 是 local-first 的 AI 記憶引擎, 主張`逐字儲存` (verbatim storage) 而非交給 LLM 摘要改寫, 搭配 `wing`/`room`/`drawer` 空間索引與 `SQLite` 時態知識圖譜 (`KnowledgeGraph`). 最大優勢是核心檢索路徑可零 API 呼叫完全離線執行 (`LongMemEval` raw R@5 `96.6%`), 且提供 3-tool 輕量 `MCP` (`mempalace-light-mcp`) 與代理 proxy (`mempalace-mcp`) 控制 token 與記憶體開銷. 最大限制是預設 embedding 仍為純英文的 `minilm`, 入庫管線沒有內容級 secret/PII 遮罩過濾, 且雜訊耐受度較弱 (`MemBench` noisy 類僅 `43.4%`).

與同類專案對比: [claude-mem](claude-mem.md) 用第二個 observer LLM 壓縮 tool call 並已在本機安裝; [agentmemory](agentmemory.md) 走常駐 REST server, 具 secret 過濾與遺忘衰減曲線; [memsearch](memsearch.md) 以每日 `.md` 作為單一真實來源並以 Milvus 建置可重建索引; [gbrain](../gbrain.md) 則聚焦 Obsidian/公司文件與 `gbrain think` 合成問答. 建議`觀望`: 本機已安裝 `claude-mem` (`v17.2.4`) 且 `~/.claude/` 設定由 `cc-plugin` symlink 管理, 同時掛載 auto-save hooks 會引發重複捕捉與設定衝突; 僅在需要 "零 observer 費用" 或搶救 30 天過期前的歷史 JSONL transcript 時才單獨引入.

## 它是什麼 (What is it)

MemPalace 不是單純的 Claude skill (`skills/` 的 3 個 skill 僅負責引導安裝與召回協議, 不包含 CLI 或 server 本體, 見 `README.md:59-63`), 而是一套 `Python` 3.10+ 的本機記憶系統, 核心架構如下:

| 元件 | 機制與實作位置 |
| --- | --- |
| Palace 空間模型 | 專案/人對應 `wing`, 主題對應 `room`, 原文切塊為 `drawer` (`CHUNK_SIZE=800` 字元, `convo_miner.py:181`, `config.py:416`), 另有 `closet` 索引指標在檢索時作距離加權而非硬過濾 (`searcher/query.py:435-441`) |
| 4 層記憶堆疊 | `L0` Identity (`~/.mempalace/identity.txt`), `L1` Essential Story (`MAX_DRAWERS=15`, `MAX_CHARS=3200`), `L2` On-Demand (`wing`/`room` 過濾), `L3` Deep Search (`layers.py:8-13,432-433`) |
| Storage 後端 | 可插拔介面 (`backends/base.py`): 預設 `chroma`, 另有 `sqlite_exact`, `rust_exact` (原生 Rust 掃同一 SQLite 檔), `milvus`, `qdrant`, `pgvector` (`README.md:196-206`, `pyproject.toml:58-65`) |
| Knowledge Graph | 本機 `SQLite` 儲存 entity-relationship triples, 支援 `valid_from`/`valid_to`, `as_of`, `invalidate`, `supersede`, `timeline` (`knowledge_graph.py:1-36`) |
| MCP 介面 | 完整版 `47` 個 tools (`mcp_server/schemas.py:8-1172`), 輕量版 `mempalace-light-mcp` 透過 PQL/Command DSL 收斂為 `3` 個 tools (`palace_query`, `palace_exec`, `palace_coordinate`, `mcp_light_server.py:5-8`), 另以 `mcp_proxy.py` 共用單一 hub |
| Hooks 與寫入排程 | 支援 Claude Code, Codex, Cursor, Antigravity (`hooks/antigravity/`) 與可選背景寫入 `daemon` (`daemon.py:1-6`); 每 `15` 則使用者訊息 (`SAVE_INTERVAL=15`) 與 `PreCompact`/`SessionEnd` 自動挖掘 JSONL (`hooks_cli.py:44`, `hooks/README.md:26-30`) |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 檢索品質與逐字保真 | 原文不經 LLM 改寫, `LongMemEval` raw R@5 `96.6%` / held-out hybrid `98.4%`; runtime 採 vector + Okapi-BM25 (`0.6/0.4`) 與 closet rank boost | 預設 `embedding_model` 為純英文 `minilm`; `L1` 缺 `importance` 評分退化成依 `filed_at` 排序; 含干擾雜訊的 `MemBench` noisy 僅 `43.4%` | 強於忠實溯源, 中文使用須改設 `embeddinggemma` |
| Token 與運算成本 | 預設靜默背景挖掘與搜尋零 LLM token 費用; `L0+L1` wake-up 限縮約 `600-900` tokens (`未實測`); `mcp_light_server` 縮減 tool schema 至 `3` 個 | 47 個完整 MCP tools (`schemas.py` `56,414` bytes) 佔用大量 context; 本機 ONNX embedding 與 `daemon` 需額外 CPU/RAM 與 `~300 MB` 磁碟 | 省下持續 LLM observer 費用, 換取本機向量算力 |
| 隱私與本機主權 | 預設全本機 `ChromaDB`/`SQLite` + ONNX; 外部 LLM/embedding endpoint 具 `endpoint_is_local()` 檢查與 `require_external_consent` 閘道; `fence_stored_memory` 防 prompt injection | 對話/檔案挖掘與 `add_drawer` 沒有內建 `<private>` 標籤或 secret/API key 遮罩過濾; `redact_secrets` 僅保護 log 與 error 訊息內的連線金鑰 | 網路外洩防護嚴謹, 但本機索引會原封不動收錄敏感字串 |
| 整合與維運負擔 | 支援跨 agent (`Claude Code`, `Codex`, `Cursor`, `Antigravity`) 與多格式匯入; `chroma_disk_guard` 與 `repair` 工具完善; `mcp_proxy` 減輕多開記憶體 | `ChromaDB` 曾有 HNSW/SQLite 脫鉤與 `link_lists.bin` 膨脹風險; `python` 環境與 `claude-mem` hooks 衝突; 更新檢查與版本遷移規則多 | 工程防呆齊全但結構龐大, 與既有 `claude-mem` 共存成本高 |

### 檢索品質與逐字保真

- 證據:
  - 逐字切塊 `CHUNK_SIZE=800` 字元 (`mempalace/convo_miner.py:181`, `mempalace/config.py:416`), 保留原始對話與 tool output; 另有 `retention.py:19-25` 標記 `convo`/`sweep`/`diary`/`manual` 為 `PRESERVE`, 避免 re-mine 誤刪記憶.
  - Benchmark 數據 (`benchmarks/BENCHMARKS.md:28-33,104,191-198,605-624,690-710`): `LongMemEval` 500 題 raw `ChromaDB` R@5 `96.6%` (`all-MiniLM-L6-v2`, `benchmarks/longmemeval_bench.py:100-116`), `hybrid_v4` 在 450 題 held-out 達 R@5 `98.4%` / R@10 `99.8%`; `LoCoMo` `hybrid_v5` R@10 `88.9%`; `ConvoMem` `92.9%`; `MemBench` 整體 `80.3%`, 但 `noisy` 類僅 `43.4%`.
  - Runtime 搜尋 (`mempalace/searcher/query.py:435-480`, `mempalace/searcher/ranking.py:170-218`): 預設結合向量距離與 `closet` ordinal boost (`[0.40, 0.25, 0.15, 0.08, 0.04]`), 再用 `0.6 * vec_sim + 0.4 * bm25_norm` 重排; `candidate_strategy="union"` 可額外併入 FTS5/BM25 候選 (`mempalace/searcher/query.py:339-345`).
  - 預設 embedding 與 `L1` 實作限制: `mempalace/config.py:1192` 預設 `embedding_model` 為 `"minilm"` (註明 English-only, `mempalace/embedding.py:11-15` 指出跨語言餘弦相似度 `minilm` 約 `0.35`, `embeddinggemma` 約 `0.88`, 未在本機實測); `mempalace/layers.py:392-398` 註解承認寫入管線未填 `importance` 欄位, 導致 `L1` 實際退化為依 `filed_at` 由新到舊排序.
- 優勢: 不依賴 LLM 摘要決策, 完整保留決策原因, 權衡脈絡與原始程式碼/指令輸出; `LongMemEval` R@5 即使不開 LLM rerank 仍達 `96.6%-98.4%`.
- 劣勢: 若未在 `init` 指定 `embeddinggemma`, 中文記憶召回率將顯著受限 (`推論`, 依 `embedding.py:14-15` 跨語言指標); 且逐字儲存面對大量重複或無關雜訊時容易稀釋向量命中率 (`MemBench` `noisy` `43.4%`).
- 結論: 適合重視 "原話與技術細節可追溯" 的場景, 但繁中環境務必切換為 `embeddinggemma` 或外接多語 `openai-compat` embedder.

### Token 與運算成本

- 證據:
  - 零 LLM 寫入成本: `hooks/README.md:216-218` 與 `mempalace/hooks_cli.py:44,161-166` 顯示預設以靜默模式 (`silent_save`) 在背景直接解析 JSONL 寫入, 不像早期版本要求主對話額外輸出摘要 (官方估省下約 `$1/session`, `未實測`).
  - Wake-up 預算控制: `mempalace/layers.py:8-13,432-434` 設定 `L0` ~100 tokens + `L1` 最多 `15` 筆或 `3200` 字元 (`~800` tokens), 合計 `wake_up()` 約 `600-900` tokens (`未實測`), 並限制 hook 讀取超時預算 `_RECENT_READ_BUDGET = 0.3` 秒 (`layers.py:108`).
  - MCP tool schema 體積: 完整 `mempalace/mcp_server/schemas.py` 達 `56,414` bytes (`47` 個 tool 定義); 對此專案提供 `mempalace-light-mcp` (`mempalace/mcp_light_server.py:5-8`), 以 PQL/Command DSL 將 `47` 個工具壓縮為 `3` 個入口.
  - 本機運算與磁碟開銷: `embeddinggemma` ONNX q8 模型約 `~300 MB` (`README.md:337`, `embedding.py:433`); 預設 ONNX 執行緒上限 `embedding_threads` 為邏輯 CPU 數的一半 (`config.py:1219`); Apple Silicon 因 CoreML 對 `embeddinggemma` 會產出 NaN/全零向量而強制跳過 CoreML 改走 CPU, 在 M4 Max 實測約 `16.0 docs/s` (`embedding.py:156-166`, 官方註解數據, 本機 `未實測`); `mcp_proxy.py:6-13` 記載若不使用共用 hub, 單一直接載入 `chromadb` 的 MCP 行程就佔 `~77 MB` RAM.
- 優勢: 完全省下類似 `claude-mem` observer agent 的持續 LLM API 費用, 且 `L0+L1` 注入長度與 `mcp-light-server` 對 context window 相當友善.
- 劣勢: 若未啟用 `mempalace-light-mcp` 而直接掛載 47 個 tool schema, 每次對話會先消耗顯著 system prompt token (`推論`, 依 `schemas.py` `56,414` bytes 體積推算); 在 Apple Silicon 上大量 backfill 歷史 transcript 時全靠 CPU 跑 ONNX 仍會吃滿半數核心.
- 結論: 長期 API 費用趨近於零, 建議搭配 `mempalace-light-mcp` 與 `mcp_proxy` (共用 hub) 以壓低 context 與 RAM 消耗.

### 隱私與本機主權

- 證據:
  - 本機儲存與自願外連閘道: `mempalace/normalize.py:19` 與 `mempalace/knowledge_graph.py:11-15` 全數落地本機 `ChromaDB` / `SQLite`; `mempalace/llm_client.py:89-145` 實作 `endpoint_is_local()` (僅放行 loopback, RFC 1918, `.local`, Tailscale CGNAT `100.64.0.0/10`), 若在 `init` 指向外部 LLM API 會觸發 `require_external_consent` 互動確認 (`cli/cmd_init.py:74-109`), 外部 embedding URL 亦會印出警告 (`embedding.py:865-875`).
  - 版本檢查 opt-in: `mempalace/update_awareness.py:130-143` 預設停用對 PyPI 的版本檢查 (`enabled: false`), 需明確開啟才連線 `https://pypi.org/pypi/mempalace/json`.
  - Prompt injection 防護: `mempalace/layers.py:309-327` 的 `fence_stored_memory()` 會以內容 SHA-256 前 16 碼產生隨機感但確定性的 `<stored-memory-<hash>>` 圍欄並加註不得執行記憶內指令.
  - 缺乏內容級機密遮罩: 檢索 `mempalace/` 全目錄的 `redact_secrets` (`llm_client.py:344`, `embedding.py:867-890`) 僅用於遮罩 error message 與 log 中的 API URL/key; `convo_miner.py`, `miner.py`, `normalize.py`, `tools_write.py` 對存入 `drawer` 的文字沒有內建 secret scanning 或類似 `claude-mem` 的 `<private>` 標籤排除 (`normalize.py:65-72` 的 `_NOISE_TAGS` 僅移除系統標籤).
- 優勢: 預設完全零對外連線, 無預設 telemetry (相較 `claude-mem` 需手動關 analytics), 且有完善的外部端點防誤觸與 stored-memory 防注入圍欄.
- 劣勢: 所有對話中的環境變數值, 貼上的 token 或私密片段都會 "逐字" 進入本機向量庫與 FTS5; 若後續切換為雲端 `openai-compat` embedding 或啟用 shared hub, 缺乏入庫前的自動化脫敏層將成為曝險點.
- 結論: 本機主權極高, 但需自行確保不將含未遮罩機密的 palace 目錄同步至雲端或開啟遠端 embedding.

### 整合與維運負擔

- 證據:
  - 安裝隔離與跨工具支援: `pyproject.toml:28-46` 依賴 `chromadb>=1.5.4`, `huggingface_hub`, `tokenizers`, `numpy`, 官方建議以 `uv tool install` 或 Docker (`ghcr.io/mempalace/mempalace`) 隔離安裝 (`README.md:75-115`); 已提供 Claude Code (`.claude-plugin/`), Codex (`.codex-plugin/`), Cursor (`hooks/cursor/`), Antigravity (`hooks/antigravity/install.sh` 或 `plugins/mempalace/`) 的 hook 與 plugin.
  - 既有環境與索引維運風險: `mempalace/backends/chroma_disk_guard.py:1-21` 揭露 `ChromaDB` HNSW writer 曾出現 `link_lists.bin` 失控膨脹或與 `chroma.sqlite3` 脫鉤的問題 (`skills/mempalace-recall/SKILL.md:106-116` 專章記錄需停機執行 `mempalace repair --mode from-sqlite`); 另 `CHANGELOG.md:13-35` 顯示大版本升級常要求執行 wing 遷移或一次性全量重讀指紋.
  - 本機環境現況檢查: 執行 `which mempalace` 回傳未安裝, `~/.mempalace`, `~/.config/mempalace`, `~/.gemini/config/plugins/mempalace` 均不存在; 但 `~/.claude/plugins/` 已有 `claude-mem` (`v16.0.0`), 且 `~/.claude/settings.json` 與 `~/.claude/CLAUDE.md` 為指向 `/Users/shuk/projects/ai/cc-plugin/plugins/default/` 的 symlink.
- 優勢: 支援本機多數主流 CLI/IDE (`Claude Code`, `Codex`, `Antigravity`), 且針對 ChromaDB 的鎖死/損毀/膨脹問題已有成熟的 `chroma_disk_guard`, `sqlite_salvage` 與 `repair` 防護機制.
- 劣勢: 程式碼庫龐大且狀態機複雜 (`daemon` + `hub` + `chroma` + `sqlite` + 多 harness hooks), 跨版本升級注意事項多; 且因為無法與 `claude-mem` 同時掛載 hooks, 加上 `~/.claude/` 設定受 `cc-plugin` 控管, 導入會直接牽動現有工作流重構.
- 結論: 獨立使用時維運機制完整, 但在已運行 `claude-mem` 與 `cc-plugin` 的本機環境中導入摩擦偏高.

## 細節 (Details)

### 安裝與常用指令 (若決定試用)

```bash
uv tool install mempalace
mempalace init ~/projects/myapp --embedding-model embeddinggemma --no-llm
mempalace mine ~/.claude/projects/ --mode convos
mempalace search "why did we switch to GraphQL"
mempalace wake-up
mempalace sweep ~/.claude/projects/   # 逐則訊息細粒度索引, 可重跑
```

- 輕量 MCP server entry point: `mempalace-light-mcp` (`pyproject.toml:56`), 可取代預設 `mempalace-mcp` (`47` tools) 以節省 context.
- Alternative backend (避開 ChromaDB HNSW 風險): `--backend sqlite_exact` 或編譯 `rust_exact` (`README.md:198-206`).

### 本機現況與注意事項

- 本機現況 (2026-12-07 實測): `mempalace` `未安裝` (`which mempalace` 無結果, 無設定與 palace 目錄); `~/.claude/CLAUDE.md` 與 `settings.json` 由 `cc-plugin` symlink 管理, 且已安裝 `claude-mem` `17.2.4`.
- Claude Code transcript 保存期限: 上游在 `README.md:20` 警告 Claude Code JSONL 預設 30 天後清理; 若要保留完整歷史又不切走 `claude-mem`, 可僅執行一次性離線 `mempalace mine --mode convos` 而**不要**掛載 MemPalace hooks (`claude-mem.md` 與 `hooks/README.md` 皆建議兩套 hooks 不並存).
- Apple Silicon 與安全提醒: Apple Silicon 預設走 CPU ONNX (CoreML 會產生無效向量, `embedding.py:156-166`); 更換 embedding model 後須跑 `mempalace repair rebuild-index`; 官方僅認 GitHub (`MemPalace/mempalace`), PyPI (`mempalace`) 與 `mempalaceofficial.com`, 需防範冒名網站 (`README.md:16-17`).

## 相關參考 (References)

- [claude-mem](claude-mem.md)
- [agentmemory](agentmemory.md)
- [memsearch](memsearch.md)
- [gbrain](../gbrain.md)
- 官方儲存庫: [MemPalace/mempalace](https://github.com/MemPalace/mempalace)
- Benchmark 細節與限制: [benchmarks/BENCHMARKS.md](https://github.com/MemPalace/mempalace/blob/develop/benchmarks/BENCHMARKS.md)
- PyPI 套件: [mempalace](https://pypi.org/project/mempalace/)
