# memsearch

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/zilliztech/memsearch |
| Type | `project` |
| Author / License | Zilliz (`zilliztech`) / `MIT` |
| Stats | 3010 stars, 303 forks, 272 open issues, last commit `2026-12-03`, latest release `v0.4.27` (`2026-11-30`) (2026-12-07 via GitHub API) |
| Noted | 2026-12-07 |
| Brief | 以 Markdown 為單一真實來源, 透過 Milvus 做混合語意索引並以各 Agent Plugin 自動捕捉跨平台 Session 記憶的工具與函式庫 |

## 摘要 (Summary)

`memsearch` 是 Zilliz 開發的跨平台 AI Coding Agent Session 記憶系統與 Markdown 語意檢索引擎. 最大優勢在於把每日 `.memsearch/memory/YYYY-MM-DD.md` 作為單一真實來源 (可讀, 可 Git 版控), Milvus 僅作可隨時重建的 shadow index, 並透過 7 個平台的原生 Plugin 共用同一份記憶, 搭配 `context: fork` 的 3 層漸進揭露 (`search -> expand -> transcript`) 控制主對話 context 成本. 最大限制在於預設的 Milvus Lite 因檔案鎖而停用即時 `watch` 與跨進程併發寫入, 且 `Stop` hook 沒有內建敏感資訊或 `<private>` 過濾, 亦缺乏關聯圖譜. 對比同類工具: [claude-mem](claude-mem.md) 用 SQLite/Chroma 存 LLM 壓縮 observation, [MemPalace](mempalace.md) 存逐字原文與時間線圖譜, [agentmemory](agentmemory.md) 靠常駐 Server 整合四層記憶與圖譜, [GBrain](../gbrain.md) 面向個人/公司知識庫與 CRM 整合, [CodeGraph](../codegraph.md) 索引程式碼 AST 結構; 考量本機已裝 `claude-mem` 且 `memsearch` 尚無敏感字串遮罩, 建議 `觀望` (僅在需要純 Markdown 版控或跨 Claude Code / Codex / Antigravity 共享記憶時再替換既有 hooks).

## 它是什麼 (What is it)

`memsearch` 解決 coding agent 跨 session 失憶與多工具記憶孤島問題, 核心分成下層 Python 引擎 (`CLI` / `MemSearch` API) 與上層各平台 Plugin (`hooks` + `skills`).

| 層級 | 元件 | 實際行為 |
| --- | --- | --- |
| 真實來源 | `.memsearch/memory/YYYY-MM-DD.md` | 每個 turn 由摘要 LLM 追加至當日 Markdown, 附 `<!-- session:UUID turn:UUID transcript:PATH -->` 錨點 |
| 索引引擎 | `Scanner` -> `Chunker` -> `Embedder` -> `MilvusStore` | 依 Markdown heading 切塊並算 SHA-256 複合 PK 去重; 單一 Milvus collection 同時存 dense vector 與 BM25 sparse vector, 以 RRF (k=60) 融合 |
| 捕捉介面 | 7 個平台 Plugins (`Claude Code`, `Codex`, `Antigravity`, `DSH`, `OpenClaw`, `OpenCode`, `WorkBuddy`) | `SessionStart` 啟動背景索引並注入最近日誌預覽; `UserPromptSubmit` 注入 recall 提示; `Stop` 解析最後一輪純文字並摘要寫盤 |
| 召回介面 | `memory-recall` Skill (`L1 -> L2 -> L3`) | 在隔離 context 依序執行 `memsearch search` (片段) -> `memsearch expand` (完整段落) -> `memsearch transcript` (原始 JSONL 對話) |
| 進階維護 | `PROJECT.md` / `USER.md` / `skill-candidates` | 預設關閉 (`enabled=false`); 開啟後按時間間隔與輸入 digest 離線更新專案/個人筆記或提煉重複流程為候選 skill |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 檢索與索引架構 | Markdown 為真實來源可重建索引; 原生 Dense + BM25 + RRF, 本機 `bge-m3` 雙語表現佳 | 無 Knowledge Graph, multi-hop 偏弱; chunk ID 綁定行號致上游插入改動會觸發後續重算 | 適合日誌與條目檢索, 弱於跨文件關係推理 |
| Token 與運算成本 | `SessionStart` 上限 1800 bytes, `memory-recall` 跑 `context: fork` 隔離; 預設本機 ONNX 免 embedding API 費 | 每輪 `Stop` 預設呼叫 `haiku` 摘要; `UserPromptSubmit` 每輪注入短提示; ONNX 需本機 CPU 與 ~558 MB 模型 | 主對話 context 極省, 寫入仍有小額摘要 LLM 成本 |
| 隱私與資料邊界 | 預設資料留本機, 無 telemetry 上報; `.memsearch.toml` 白名單防 repo 劫持 endpoint/key | 無 `<private>` 標籤或 secret 自動遮罩; 未裝 CLI 時 `SessionStart` 會 `curl \| sh` 裝 `uv` 與拉套件 | 防設定劫持佳, 但缺少對話敏感資料遮罩 |
| 整合方式與維運負擔 | 免常駐 HTTP daemon, 跨 7 個 agent 共用同套記憶格式與 `ms_*` collection 命名 | Milvus Lite 單檔鎖迫使關閉 `watch` 並限制併發; 與現有 `claude-mem` hooks 互斥 | 跨平台整合度高, 但 Lite 模式無法即時增量索引 |

### 檢索與索引架構

- 證據:
  - `src/memsearch/chunker.py:65-142`: `chunk_markdown()` 依 `#{1,6}` 標題切塊 (`max_chunk_size=1500` 字元, `overlap_lines=2`), `clean_content_for_embedding()` 先移除 HTML 註解避免 UUID 稀釋向量, 再以 `compute_chunk_id()` 計算 `markdown:source:startLine:endLine:contentHash:model` 的 16 碼 SHA-256 作為去重鍵.
  - `src/memsearch/store.py:148-179,242-298`: 建立含 `FLOAT_VECTOR` (`FLAT` + `COSINE`) 與 `SPARSE_FLOAT_VECTOR` (由 Milvus `FunctionType.BM25` 自動生成) 的 collection, 透過 `hybrid_search` 與 `RRFRanker(k=60)` 融合分數.
  - `src/memsearch/reranker.py:13-54` 與 `src/memsearch/jev_reranker.py:14-121`: Reranker 預設關閉 (`config.py:99`), 開啟後會拉取 `top_k * 3` 筆候選 (`core.py:255`) 並支援本機 ONNX (`gte-reranker-modernbert-base`) 或遠端 `jev:*`.
  - `evaluation/README.md:25,63-78` 與 `evaluation/reranking-evaluation.md:105-115,180`: 上游自建 955 chunks / 2172 題中英基準 (`未實測`本機語料) 中, `bge-m3-onnx-int8` 達 `zh R@5=0.776`, `en R@5=0.814`, 優於 `openai/text-embedding-3-small` (`0.717 / 0.767`); 跨文件 `multi_hop` 在 frozen order 僅 `0.6212`, 加 Voyage `rerank-3` 後升至 `0.6831`.
- 優勢: 兼具 Markdown 可讀性與單一引擎內建的 Hybrid Search, 中英文預設本機模型表現優於多數輕量開源模型.
- 劣勢: 缺少實體與時間線圖譜, 跨頁關聯推理有限; chunk ID 包含 `start_line` / `end_line`, 若手動在既有 `.md` 檔案前段新增段落, 該檔後半部所有 chunk 皆會換 hash 而重新 embed; `FLAT` 索引在大規模語料下的延遲表現 `未實測`.
- 結論: 條目與事件型記憶的混合檢索體質紮實, 但不適合需要多跳知識圖譜推論的場景.

### Token 與運算成本

- 證據:
  - `plugins/claude-code/hooks/session-start.sh:159-162,305-343`: 僅載入最近 2 個每日 `.md` 檔的預覽, 硬性限制 `RECENT_MEMORY_MAX_LINES=40` 與 `RECENT_MEMORY_MAX_BYTES=1800` (避開 Claude Code 約 2 KB 的 hook context 截斷上限).
  - `plugins/claude-code/skills/memory-recall/SKILL.md:4,28-38`: `memory-recall` 設定 `context: fork`, 將 L1/L2/L3 搜尋指令與結果留在 subagent 處理, 只回傳精簡摘要.
  - `plugins/claude-code/hooks/stop.sh:165-192` 與 `plugins/claude-code/hooks/parse-transcript.sh:39-99`: 每個 turn 結束只擷取最後一個 user 訊息到 EOF 的純文字 (跳過 `tool_use`, `tool_result`, `thinking`), 預設呼叫 `claude -p --model haiku --tools ""` 產出 2-10 點條列.
  - `src/memsearch/embeddings/onnx.py:26` 與 `evaluation/README.md:48`: Plugin 預設將 `embedding.provider` 設為 `onnx` (`gpahal/bge-m3-onnx-int8`, ~558 MB), 本機 CPU 執行免付 embedding API 費; `maintenance.py:31-32,154` 的進階維護預設關閉 (`MAX_PROMPT_CHARS=80_000`, 最短間隔 `24h`).
- 優勢: 主對話幾乎無額外 token 負擔, 且 embedding 零 API 費用; 摘要階段不送入龐大的 tool 執行結果, 寫入成本比全量觀察器低.
- 劣勢: 每次對話輪次仍會背景觸發一次 `haiku` (或設定的摘要模型) 推論, 高頻短對話時會累積額度消耗; 每次長於 10 字元的 prompt 都會觸發 `UserPromptSubmit` 注入提示 (`user-prompt-submit.sh:10-28`); ONNX 本機 CPU 推論延遲與記憶體峰值在 Mac 上 `未實測`.
- 結論: 讀寫兩端的 token 節流設計嚴謹, 成本主要來自本機 CPU 運算與每輪輕量摘要呼叫.

### 隱私與資料邊界

- 證據:
  - `src/memsearch/config.py:34-46`: `_PROJECT_CONFIG_ALLOWED_PATHS` 嚴格限制專案內 `.memsearch.toml` 只能修改 collection 名稱, batch size, chunking, ignore 與 debounce, 禁止專案設定檔覆蓋 `milvus.uri`, `embedding.base_url`, `api_key`, `llm` 與 `prompts`.
  - `src/memsearch/embeddings/onnx.py:42-94`: ONNX 優先以 `local_files_only=True` 讀取本地快取, 避免每次啟動連線 HuggingFace; 以 `grep` 掃描 `src/` 與 `plugins/claude-code/`, 未發現 telemetry 或 analytics 上報邏輯.
  - `plugins/claude-code/hooks/stop.sh:165-239` 與 `plugins/claude-code/hooks/parse-transcript.sh:71-98`: 原始碼中不存在敏感字串遮罩或 `<private>` 排除邏輯, 對話中的純文字會直接送交摘要 LLM 並寫入 `.memsearch/memory/*.md`.
  - `plugins/claude-code/hooks/session-start.sh:24-33` 與 `plugins/claude-code/hooks/common.sh:320-328`: 若環境找不到 `memsearch` 與 `uvx`, `SessionStart` 會直接下載執行 `https://astral.sh/uv/install.sh` 並跑 `uvx`; 另外每 24h 背景 `curl` PyPI JSON 檢查最新版本.
  - `src/memsearch/jev_reranker.py:14,38-40`: 啟用 `jev:*` reranker 時會把查詢與候選文本送往 `https://api.typesafe.ai/v1/systemone`.
- 優勢: 預設全本機向量化與儲存, 無隱藏遙測; 專案設定白名單有效阻擋惡意 repo 竊取憑證或外送記憶.
- 劣勢: 缺乏敏感內容過濾機制, 若在對話中貼入 token 或私密文字會被明文持久化 (僅依賴使用者在 `.gitignore` 排除 `.memsearch/` 與自行注意對話內容); `SessionStart` 的自動 `curl | sh` 裝 `uv` 行為在受控環境需先預裝 CLI 才能避開.
- 結論: 設定面安全性高且預設無遙測, 但寫入路徑缺少資料脫敏保護.

### 整合方式與維運負擔

- 證據:
  - `plugins/` 與 `CLAUDE.md:115-124`: 涵蓋 `claude-code`, `codex`, `antigravity`, `dsh`, `openclaw`, `opencode`, `workbuddy`, 透過 `derive-collection.sh` 依 git root 雜湊出 `ms_<name>_<sha256_8>` 隔離專案 (`plugins/antigravity/scripts/runtime.py:83-86`).
  - `plugins/claude-code/hooks/common.sh:502-506` 與 `plugins/claude-code/hooks/session-start.sh:274-291`: 當 `milvus.uri` 為本機路徑 (預設 `~/.memsearch/milvus.db`, 即 Milvus Lite) 時, 明確註解因檔案鎖阻擋併發而跳過 `start_watch`, 僅在 `SessionStart` 執行一次性 `index`; 唯有切換為 Milvus Server (`http://...`) 或 Zilliz Cloud 才啟用即時 `watch` 與 `stop.sh` 即時入庫 (`stop.sh:245-252`).
  - `src/memsearch/store.py:53-67`: `milvus-lite` 2.x (單檔) 與 3.x (目錄) 磁碟格式不相容, 升級遇錯需手動搬開舊檔並重建索引; Antigravity plugin 需額外以 `antigravity.lock` 序列化 Lite 檔案存取 (`plugins/antigravity/scripts/runtime.py:37-54`).
  - `pyproject.toml:18-32`: 強依賴 `pymilvus`, `milvus-lite`, `watchdog`, `openai`, `filelock` 等套件; 本機 `which memsearch` 回傳未安裝.
- 優勢: 跨平台共用單一 Markdown 目錄與一致的 collection 命名, 不需維護常駐 HTTP server (對比 `agentmemory`) 或 Bun worker (對比 `claude-mem`), 也能獨立當成 CLI/Python RAG 函式庫索引既有 `.md` 筆記.
- 劣勢: Milvus Lite 的檔案鎖導致 "當下對話寫入的記憶, 在預設本機模式下要等下次 `SessionStart` 才會進索引" (`推論`: 同一對話內尚未重新啟動前, `memsearch search` 找不到剛發生的上一輪摘要, 除非使用遠端/Docker Milvus Server 或手動看 `.md`); 且同時掛載會與本機既有的 `claude-mem` hooks 重複捕捉.
- 結論: 跨 Agent 整合生態最完整且免常駐服務, 但單機 Lite 模式的併發鎖與索引延遲是主要維運折衷.

## 細節 (Details)

- 本機現況: `未安裝` (`which memsearch` 無結果).
- 安裝方式:
  ```bash
  # 全域 CLI + 本機 ONNX embedding (無需 API key)
  uv tool install "memsearch[onnx]"

  # Claude Code plugin
  /plugin marketplace add zilliztech/memsearch
  /plugin install memsearch

  # Antigravity plugin
  agy plugin install https://github.com/zilliztech/memsearch/tree/main/plugins/antigravity
  ```
- 常用指令與設定位置:
  - 全域設定 `~/.memsearch/config.toml`, 專案設定 `.memsearch.toml` (受白名單限制), 預設資料庫 `~/.memsearch/milvus.db`, 專案記憶目錄 `.memsearch/memory/`.
  - `memsearch index <path>` / `memsearch search "<query>" --top-k 5` / `memsearch expand <chunk_hash>` / `memsearch transcript <jsonl> --turn <uuid>` / `memsearch watch <path>` / `memsearch compact` / `memsearch stats` / `memsearch reset --yes`.
  - 若搭配已啟用 `cc-plugin` 或 `claude-mem` 的環境, 需擇一啟用 auto-capture hooks, 並確認 `.gitignore` 是否忽略 `.memsearch/`.

## 相關參考 (References)

- [Claude-Mem](claude-mem.md)
- [MemPalace](mempalace.md)
- [AgentMemory](agentmemory.md)
- [GBrain](../gbrain.md)
- [CodeGraph](../codegraph.md)
- [memsearch 官方文件](https://zilliztech.github.io/memsearch/)
- [memsearch 設計哲學與競品比較](https://github.com/zilliztech/memsearch/blob/main/docs/design-philosophy.md)
- [Embedding 與 Reranking 評估報告](https://github.com/zilliztech/memsearch/blob/main/evaluation/README.md)
