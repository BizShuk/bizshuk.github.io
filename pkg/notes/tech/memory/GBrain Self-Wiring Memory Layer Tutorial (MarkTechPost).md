# A Step-by-Step Coding Tutorial to Implement GBrain: The Self-Wiring Memory Layer (MarkTechPost)

## Brief and link

- **完整連結**: https://www.marktechpost.com/2026/05/22/a-step-by-step-coding-tutorial-to-implement-gbrain-the-self-wiring-memory-layer-built-by-y-combinators-garry-tan-for-ai-agents/
- **內容簡介**: MarkTechPost 於 `2026-05-22` 發布的實作教學 (作者 `Asif Razzaq`, 依 `search_web` 摘要確認), 示範如何以本地 `PGLite` 與 `Markdown` 筆記庫建立 Y Combinator CEO Garry Tan 開源的 `GBrain` 持久記憶層. **存取限制說明**: 直接抓取 MarkTechPost 原文頁面時回傳 `HTTP 403` 與 Cloudflare `cf-mitigated: challenge` 驗證頁, 依規範未進行任何繞過; 本筆記主要依據 MarkTechPost 官方公開的配套 Notebook ([gbrain-tutorial.ipynb](https://github.com/MARKTECHPOST-AI-MEDIA-INC/AI-Agents-Projects-Tutorials/blob/main/Agentic%20AI%20Codes/gbrain-tutorial.ipynb)) 逐格程式碼與實測輸出, 輔以 `search_web` 搜尋摘要整理, 並對照官方 [garrytan/gbrain](https://github.com/garrytan/gbrain) 現況 (`2026-12-07`) 標出版本演進差異. 若網頁正文中另有未收錄於 `gbrain-tutorial.ipynb` 的文字段落, 本筆記標記為 `未知`.

## Keypoints

- **版本定位與規模背景 (來源: MarkTechPost `gbrain-tutorial.ipynb`)**:
  - 教學實作鎖定 `GBrain v0.38.2.0` (commit `3de06b6c`, 搭配 `Bun 1.3.14`), 定位為解決 AI agent 跨 session 失憶問題的 `markdown-first` 記憶層.
  - Notebook 引述 Garry Tan 個人 `OpenClaw` 與 `Hermes` 部署規模: `146,646` 頁, `24,585` 位聯絡人, `5,339` 家公司與 `66` 個自主排程 cron jobs.
  - 核心設計哲學為 `thin harness, fat skills`: 執行期保持精簡, 將領域判斷與工作流程留在可版本控制的 `Markdown` 檔案中, 每次 commit 即成為 agent 下次喚醒時的永久脈絡.
- **Step 1-2 環境安裝與本地初始化 (來源: `gbrain-tutorial.ipynb` 與官方 README 對照)**:
  - 教學中使用 `bun install -g github:garrytan/gbrain` (最低 `Bun >= 1.3.10`; 失敗備案為 `git clone` 後執行 `bun install && bun link`).
  - **版本差異 (對照官方 `garrytan/gbrain` README, `2026-12-07`)**: 現版官方文件改要求 `Bun 1.4.4+`, 建議固定安裝 `#stable` 分支 (`bun install -g github:garrytan/gbrain#stable`), 亦提供驗證 SHA-256 的 `scripts/install.sh` 二進位安裝腳本, 並明確警告 `npm` 上的同名套件 `gbrain` 與本專案無關.
  - 執行 `gbrain init --pglite --no-embedding` 會在 `~/.gbrain/brain.pglite` 建立內嵌式 `Postgres 17` (WASM 版 `PGLite`), 無須 Docker 或獨立資料庫伺服器 (`v0.38.2.0` 實測執行 Schema `1 -> 85` 共 81 個 migrations). 加上 `--no-embedding` 可先跳過 embedding API key, 方便無金鑰離線驗證.
- **Step 3-4 `Compiled Truth + Timeline` 筆記格式與匯入 (來源: `gbrain-tutorial.ipynb`)**:
  - 每份 `Markdown` 筆記採兩段式結構: 上半部放 YAML frontmatter (`type`, `title`, `tags`) 與目前最佳共識 (`compiled truth`), `---` 分隔線以下放只增不減的日期時間軸 (`append-only evidence trail`).
  - **實作陷阱 (Gotcha)**: `[[wikilinks]]` 必須寫完整 slug 路徑 (例如 `[[companies/acme-ai]]`, `[[people/alice-chen]]`), 若只寫短名稱 `[[alice-chen]]`, 圖譜擷取器會靜默忽略並產生 `0` 條邊.
  - `gbrain import ~/my-brain/ --no-embed` 具冪等性 (idempotent), 以 `SHA-256` 內容雜湊比對未變更檔案並略過, 匯入後可用 `gbrain list` 與 `gbrain stats` 檢視.
- **Step 5 零 LLM 呼叫的自組知識圖譜 (Self-Wiring Knowledge Graph, 來源: `gbrain-tutorial.ipynb`)**:
  - 執行 `gbrain extract links --source db` 以純 regex 與規則推斷將 `wikilinks` 轉為具型別的關係邊 (`zero LLM calls`).
  - 推斷優先序為 `FOUNDED -> INVESTED -> ADVISES -> WORKS_AT -> MENTIONS`. 例如 `"Founder and CEO of [[companies/acme-ai]]"` 會抽出 `alice-chen --works_at--> acme-ai`; `"Founded by [[people/alice-chen]]"` 會抽出 `acme-ai --founded--> alice-chen`.
  - 可透過 `gbrain graph-query <slug> --depth 1` 與 `gbrain backlinks <slug>` 進行結構化一跳查詢; Notebook 引述 `BrainBench` (240 頁測試集) 數據指出, 啟用圖譜結構通道可帶來 `+31.4-point P@5` 領先.
- **Step 6 雙軌檢索機制: `search` vs `query` (來源: `gbrain-tutorial.ipynb`)**:
  - `gbrain search "<keyword>"`: 僅使用 Postgres `tsvector` 的 `BM25` 關鍵字檢索, 免 embedding key 即可運作.
  - `gbrain query "<natural language>"`: 完整混合檢索 (Hybrid Search), 結合 `pgvector` HNSW 向量檢索 + `BM25` + `RRF` (`score = sum(1 / (60 + rank))`) + 選用 Anthropic Haiku 多查詢擴展 + `ZeroEntropy` reranker.
  - 需透過 `gbrain config set embedding_model <id>` 與 `gbrain embed --all` 建立向量索引 (教學列出支援 `ZeroEntropy` 預設, `OpenAI` 與 `Voyage`), 並提供 `conservative`, `balanced` (預設, 開啟 reranker), `tokenmax` 三種成本/品質模式.
- **Step 7-8 MCP 串接與自動化維運 (來源: `gbrain-tutorial.ipynb` 與官方 README 對照)**:
  - **MCP 工具暴露**: 教學實測 `gbrain --tools-json | jq length` 共計 `74` 個 snake_case 工具 (高於當時 README 所稱 `"30+"`), 包含 `get_page`, `put_page`, `search`, `query`, `add_link`, `get_backlinks`, `add_timeline_entry` 等. Claude Code 以 `claude mcp add gbrain -- gbrain serve` 註冊; Cursor / Windsurf / Claude Desktop 本機端採相同的 `stdio` JSON 設定. (對照 `2026-12-07` 官方 README: 現已新增 `gbrain setup claude-code` 一鍵配置 hooks 與指示, 並支援 `--surface starter --advertise verbs` 精簡工具面與 `gbrain.io` 託管版 HTTPS OAuth.)
  - **遠端存取與資料規模邊界**: `gbrain serve --http --port 8787` 提供 Bearer 驗證, default-deny CORS, 雙層 rate limit 與稽核日誌, 但設計上僅支援 `Postgres` (不支援本機單寫入鎖定的 `PGLite`). `PGLite` 建議上限約 `50K` 頁, 超過可用 `gbrain migrate --to supabase` 遷移.
  - **Autopilot 與 Minions 佇列**: `gbrain doctor --remediate --yes --target-score 90 --max-usd 5` 依相依順序修補知識庫並設費用上限; `gbrain autopilot --install` 可裝成每 5 分鐘執行一次的 cron. 規則分流原則為確定性作業 (抓資料, 寫頁面) 交給 shell `Minions`, 判斷型作業 (收件匣分流, 優先度評估) 交給 LLM sub-agents. `PGLite` 因獨占檔案鎖不支援背景常駐 `gbrain jobs supervisor`, 須改用 `--follow` 同步執行或遷移至 `Postgres`.
- **教學與完整評估筆記之差異 (來源: 對照 [gbrain.md](gbrain.md))**:
  - 本筆記聚焦 MarkTechPost `v0.38.2.0` 的逐步操作動手做 (PGLite 初始化, Markdown 範例, 正則建圖指令與 CLI 實測輸出); [gbrain.md](gbrain.md) 則記錄 `v0.60+` 時期的整體產品定位, `schema packs`, `gbrain think` 缺口分析與在預設 workspace 下的使用注意事項.
  - 關於 `MarkTechPost` 原文網頁內是否包含超出 Notebook (`gbrain-tutorial.ipynb`) 的額外評論或圖表, 因 `HTTP 403` Cloudflare 阻擋未取得原文 HTML: `未知`.

## References

- [A Step-by-Step Coding Tutorial to Implement GBrain: The Self-Wiring Memory Layer (MarkTechPost)](https://www.marktechpost.com/2026/05/22/a-step-by-step-coding-tutorial-to-implement-gbrain-the-self-wiring-memory-layer-built-by-y-combinators-garry-tan-for-ai-agents/)
- [MarkTechPost Companion Notebook: gbrain-tutorial.ipynb (GitHub)](https://github.com/MARKTECHPOST-AI-MEDIA-INC/AI-Agents-Projects-Tutorials/blob/main/Agentic%20AI%20Codes/gbrain-tutorial.ipynb)
- [GBrain 完整筆記與系統對照](gbrain.md)
- [garrytan/gbrain Official Repository](https://github.com/garrytan/gbrain)
- [garrytan/gbrain-evals Benchmark Repository](https://github.com/garrytan/gbrain-evals)
