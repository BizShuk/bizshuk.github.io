# last30days-skill

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/mvanhorn/last30days-skill> |
| Type | `skill` (附 Python 研究引擎, Claude Code plugin 與 Go MCP server) |
| Author / License | Matt Van Horn (`mvanhorn`) / MIT |
| Stats | 81,788 stars, 7,556 forks, last push 2026-12-07, latest release `v4.9.0` (2026-12-02), 建立於 2026-01-23 (2026-12-07 via GitHub API) |
| Noted | 2026-12-07, 閱讀版本為 `main` commit `7b4eb89` (`v4.9.0` 之後的未發佈變更也在內) |
| Brief | 給 agent 使用者的近 30 天社群研究工具: 平行搜尋 Reddit, X, YouTube, HN, Polymarket, GitHub 等來源, 排序後由 host model 寫成附引用的 brief |

## 摘要 (Summary)

- 它是什麼: `/last30days <topic>` 由 host model 擬查詢計畫, 交給本機 Python 引擎平行抓取與排序, 再由 host model 合成 brief. 適合會議前了解人物或公司, 工具比較與追蹤社群反應.
- 最大優勢: 一次涵蓋多個彼此封閉的平台, Reddit, HN, Polymarket, GitHub 免 key 可用; 來源失敗與`no-results` 分開標示, 時間窗外的內容會被降權.
- 最大限制: 範圍很大 (約 12.7 萬行 Python, 一般研究要先讀約 146 KB 指令), 而且環境中只要有 Gemini / OpenAI / xAI / OpenRouter key, 就會自動把主題與候選內容送去該 provider 重排. 本機 shell 已有 `GEMINI_API_KEY` 與 `GOOGLE_API_KEY`, 會命中這個行為.
- 宣傳落差: README 主打依 upvotes 與 likes 評分, 實際最終分數以相關性為主 (`0.60`), engagement 權重只有 `0.15`.
- 建議 `觀望`: 能力少見且維護活躍, 但輸出品質未實測; 先以免 key 來源, `LAST30DAYS_REASONING_PROVIDER=local` 與不授權 cookie 的設定試跑 2-3 個主題, 確認 brief 優於一般 web search 再長期安裝.

## 它是什麼 (What is it)

解決的問題: 一般 web search 偏向編輯內容, 模型訓練資料又落後, 社群最近一個月的討論散落在各平台. 本 skill 用一個指令把它們抓回來並合成.

| 步驟 | 執行者 | 內容 |
| --- | --- | --- |
| 1. 前置 | host model | 找 Python 3.12+, 首次執行走 setup wizard (`SKILL.md:89`, `SKILL.md:132-144`) |
| 2. 解析與計畫 | host model | 用 web search 找 X handle, subreddit, GitHub user, 寫出 JSON plan 以 `--plan -` 傳入 (`SKILL.md:185-187`) |
| 3. 抓取 | Python 引擎 | 各來源平行查詢, 正規化並過濾日期 |
| 4. 排序 | Python 引擎 | weighted RRF (Reciprocal Rank Fusion, 合併多份排名的方法) 融合, 再以 LLM 或本機公式重排 (`scripts/lib/fusion.py:949-1000`, `scripts/lib/rerank.py:289`) |
| 5. 合成 | host model | 依 11 條 `LAW` 輸出引用, 引言與統計 footer (`SKILL.md:161-202`) |

上表與下文的 `SKILL.md`, `scripts/`, `references/` 都相對於 `skills/last30days/`; 其他路徑相對於 repo root.

其他模式: `A vs B` 比較, `--competitors`, trending discovery, hiring signals, HTML 匯出, 本機 library 搜尋 (`SKILL.md:97-116`).

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 來源覆蓋與取得成本 | 4 個核心來源免 key, `yt-dlp` 再加 YouTube 與 podcasts | X 要憑證; Threads, LinkedIn 等依賴 ScrapeCreators; 中文來源少且預設關閉 | 英文科技與公司主題最划算 |
| 排序與證據品質 | 相關性優先, 窗外降權, 失敗狀態明確 | engagement 只佔 0.15; CI 評估不衡量 brief 好壞 | 排序設計合理, 與宣傳語不同 |
| 安全邊界與資料外流 | cookie 預設關閉, 無 telemetry, 揭露詳細 | 既有 LLM key 自動啟用外送; setup 安裝外部 CLI; `v4.9.0` 曾被 scanner 標 `CRITICAL` | 安裝前先鎖設定 |
| Token 與執行成本 | reference 依情境載入 | 一般研究約 146 KB 指令, 執行以分鐘計 | 適合深入研究, 不適合快速查詢 |
| 維護活躍度與可攜性 | 密集發版, 多 host 支援, 引擎零 Python 套件相依 | 變動快, 只支援最新版, 部分文件過時 | 維護強, 升級要看 changelog |

### 來源覆蓋與取得成本

- 證據:
  - `README.md:41` 與 `CONFIGURATION.md:187-197`: Reddit, HN, Polymarket, GitHub 免 key; YouTube 與 podcasts 需要 `yt-dlp`.
  - `CONFIGURATION.md:208`: X 需要 bearer token, 瀏覽器 cookie, `XAI_API_KEY`, `XQUIK_API_KEY` 或已登入的 `grok` CLI 其中之一.
  - `CONFIGURATION.md:209-213`: TikTok 與 Instagram 優先用 `SCRAPECREATORS_API_KEY`, 沒有 key 時有 `yt-dlp` 的精簡路徑; Threads, Pinterest, LinkedIn 搜尋要 key 加 opt-in. 額度為 10,000 次免費呼叫, 之後按量計費 (`README.md:293`).
  - [issue #1823](https://github.com/mvanhorn/last30days-skill/issues/1823) (2026-12-03, open): 官方 X API backend 把整個主題當 exact phrase, 回報者實測多字主題得到 0 篇, 只用前兩個關鍵字得到 15 篇.
- 優勢: 不付費就有討論 (Reddit, HN), 預測市場 (Polymarket) 與開發活動 (GitHub) 三種訊號; 公司主題另外自動讀專利與職缺頁 (`SECURITY.md:49-50`).
- 劣勢: 中文來源只有 V2EX, 掘金 (都預設關閉) 與需要本機登入服務的小紅書 (`CONFIGURATION.md:190-191`, `CONFIGURATION.md:216`); 來源表未列 PTT 與 Dcard, 微博, 知乎, Bilibili 仍是 open request ([#1841](https://github.com/mvanhorn/last30days-skill/issues/1841)). Runbook 也要求非英文主題說明英文來源可能有缺口 (`references/research-runbook.md:129-135`).
- 結論: 英文科技, 產品, 公司與公眾人物主題最適合; 台灣在地主題覆蓋不足 (`推論`, 依來源清單判斷).

### 排序與證據品質

- 證據:
  - `scripts/lib/rerank.py:1373-1396`: 最終分數 = `0.60` rerank 相關性 + `0.20` RRF + `0.10` freshness + `0.05` source quality + `0.15` engagement, 另有 Digg 佐證加分 (上限 8).
  - `scripts/lib/rerank.py:409-494`: LLM 重排 prompt 含標題, 摘要, 日期, 作者, 不含 upvotes 或 likes.
  - `scripts/lib/rerank.py:1301`, `scripts/lib/rerank.py:1310`: 本機評分判定未提到主體的候選扣 20 分, 全部日期都在窗外的候選乘 `0.35`.
  - `SKILL.md:181-183`: 沒有合格證據時要直說; `rate-limited`, `auth-failed`, `timeout` 等狀態不可寫成`nothing on X` 這類結論.
  - `tests/eval/baseline.json` 與 `docs/reference/eval.md`: CI 以錄製資料檢查 citation grounding, recency, coverage, determinism (門檻皆 1.0) 與 cluster coherence (0.8), 過程不呼叫 LLM.
- 優勢: 高流量但離題的內容不易排到前面; 引用 URL 必須逐字取自證據, 禁止重組 (`SKILL.md:193`).
- 劣勢: CI 指標驗證引擎排序結果, 不驗證 host model 寫出的 brief. `Precision@5` / `nDCG@5` 是選用的本機工具, 官方也說明不能取代較大的標註 benchmark (`docs/search-quality-eval.md`). 與一般 web search 或其他 deep research 工具的公開對照數據: `未知`.
- 結論: 排序邏輯比宣傳語保守, 對研究是好事; 最終 brief 品質要自行試跑判斷.

### 安全邊界與資料外流

- 證據:
  - LLM 外送: `scripts/lib/providers.py:518-560` 在 `auto` 下依 Gemini, OpenAI, xAI, OpenRouter 順序選用第一個有 key 的 provider; `SECURITY.md:57` 說明會送出主題, 標題, 摘要與留言, 即使 host 已傳 `--plan`. 設 `LAST30DAYS_REASONING_PROVIDER=local` 可強制本機評分 (`providers.py:520-527`, `CONFIGURATION.md:562`).
  - Cookie: `FROM_BROWSER` 未設定時不讀瀏覽器 cookie (`scripts/lib/env.py:1543-1573`). 同意後讀 X 的 `auth_token` / `ct0`; Reddit 的 `reddit_session` 另需 `REDDIT_BROWSER_CONSENT` (`env.py:1369-1374`).
  - 安裝: 首次 setup 在缺少時以 Homebrew 裝 `yt-dlp`, 並以 `npx -y @mvanhorn/printing-press-library@0.1.27` 安裝 Digg, arXiv, Techmeme, News RSS, Yahoo Finance CLI (`SECURITY.md:79`, `scripts/lib/health.py:165`).
  - Hook: Claude Code plugin 會掛 `Stop` hook, 每回合結束都執行, 偵測到完整 brief 才存檔 (`.claude-plugin/hooks.json`, `SECURITY.md:84`).
  - Scanner: [issue #1813](https://github.com/mvanhorn/last30days-skill/issues/1813) 回報 `v4.9.0` 在 skills.sh 被 Gen 與 Snyk 標 `CRITICAL`. 回報者認為 malware 項目像 false positive; 但清理指令可能對既有的 `REDDIT_THREADS_DIR` 執行 `rm -rf` 是實際缺陷. [PR #1814](https://github.com/mvanhorn/last30days-skill/pull/1814) 於 2026-12-02 22:17 UTC 合併, 晚於 `v4.9.0` 發佈 (15:27 UTC), 所以只在 `main`.
- 優勢: `SECURITY.md` 逐項列出網路目的地, 憑證順序與本機檔案, 聲明沒有 telemetry 與 update check; 抓回的內容以 `<untrusted_content>` 包住再送 LLM (`scripts/lib/rerank.py:401-407`); HTML 發佈到 `ht-ml.app` 需明確 flag (`SECURITY.md:53`).
- 劣勢: 為其他用途設定的 LLM key 會被直接拿來用, 產生費用與資料外送; 主題文字會送往每個啟用的來源, 像人名或公司名時還會送 Wikidata (`SECURITY.md:45-46`). `SECURITY.md:71` 的 cookie 清單漏列 `reddit_session`, 與原始碼不一致. 使用 X cookie 自動搜尋的帳號風險: `推論`, 未查證 X 的實際處置.
- 結論: 揭露程度高, 預設值大致保守; 需要主動處理的是 LLM key 自動啟用. 不要拿機密專案名或私人對象當主題. 本次只抽查上述路徑, 不是完整 security audit.

### Token 與執行成本

- 證據: `wc -c` 計得 `SKILL.md` 31,675 + `references/runtime.md` 11,558 + `references/research-runbook.md` 75,281 + `references/synthesis.md` 27,172 = 145,686 bytes, 都是一般主題研究必讀且要求讀完整份 (`SKILL.md:91`, `SKILL.md:99-106`). 以 4 bytes/token 粗估約 36k tokens (未實測), 不含搜尋結果. 首次 setup 再加 `references/setup-wizard.md` 45,521 bytes.
- 證據: 一般研究的 foreground timeout 設為 300,000 ms (`references/research-runbook.md:609`); 文件提到在不適合的查詢上會耗費 5 分鐘以上 (`research-runbook.md:98`).
- 優勢: 18 份 reference 依模式載入, 不會一次全讀; 追問沿用既有結果, 不重新研究 (`SKILL.md:124`).
- 劣勢: 固定指令成本高, 簡單問題不划算; 流程規則繁多, 較小的模型能否完整遵守屬 `推論`, 未實測.
- 結論: 保留給值得花數分鐘的主題, 單一事實查詢用一般 web search.

### 維護活躍度與可攜性

- 證據: 2026-11-16 至 2026-12-02 發佈 10 版 (`v4.3.0` 到 `v4.9.0`); open issues 15, closed issues 321, open PR 41, merged PR 986; 貢獻前三名 `mvanhorn` 575, `tmchow` 350, `iliaal` 150 commits (2026-12-07 via GitHub API). `pyproject.toml` 的 `dependencies = []`, `requires-python >= 3.12`, 測試覆蓋率門檻 81%.
- 優勢: 貢獻不只集中在作者一人, issue 消化快; 支援 Claude Code, Codex, Cursor, Gemini CLI, Grok, OpenClaw, claude.ai 與 Claude Desktop (`README.md:147-155`).
- 劣勢: 只有最新 release 有安全修正 (`SECURITY.md:34`), 等於必須跟著快速升級. `docs/how-search-works.md` 仍描述 Reddit 走 OpenAI Responses API, 與目前的免 key 預設路徑不符. 上游平台改版會直接影響抓取 (`推論`).
- 結論: 停更風險低; 主要成本是版本變動快, 行為以 `SKILL.md` 與 `CONFIGURATION.md` 為準.

## 細節 (Details)

- 安裝 (擇一, 兩種並存會出現兩個 `/last30days`, 見 `README.md:175`):

  ```bash
  # Claude Code plugin: 自動更新, 會掛 Stop hook
  /plugin marketplace add mvanhorn/last30days-skill
  /plugin install last30days

  # Agent Skills: 不會自動掛 hook
  npx skills add mvanhorn/last30days-skill -g
  ```

- 試跑前建議寫入 `~/.config/last30days/.env` 的設定:

  ```bash
  LAST30DAYS_REASONING_PROVIDER=local   # 不把候選內容送到 Gemini 等 provider
  FROM_BROWSER=off                      # 不讀瀏覽器 cookie
  ```

- 使用: `/last30days <topic>`, `/last30days A vs B`; 來源異常時要求執行 `doctor`.
- 觸發: `description` 只有 `Research the last 30 days; doctor diagnoses broken sources.` (`SKILL.md:4`), 沒有觸發片語清單, 以 `/last30days` 明確呼叫較可靠 (`推論`).
- 報告預設存到 `~/Documents/Last30Days` (`SECURITY.md:94`). 本 repo 的 `pkg/` 指向 `~/Documents`, 所以會出現 `pkg/Last30Days/`; 用 `LAST30DAYS_MEMORY_DIR` 改位置, 設為空值則不存報告.
- 規模: skill 目錄 19 MB, 主要是 5 個示範圖片與音訊檔; Python 126,863 行, 最大檔 `scripts/lib/pipeline.py` 10,186 行 (2026-12-07, shallow clone 以 `du` / `wc` 計).
- 本機現況 (2026-12-07):
  - `~/.claude/skills/last30days` 是失效 symlink (建立於 6 月 27 日), 目標 `~/.agents/skills/last30days` 不存在, 所以該路徑的 skill 無法使用. 是否另以 plugin 安裝: `未知` (未檢查).
  - `~/.config/last30days` 與 `~/Documents/Last30Days` 都不存在.
  - 預設 `python3` 為 3.11.14, 低於需求; Homebrew 的 `python3.14` 可用, skill 會優先找它 (`references/runtime.md`). plugin 的 `Stop` hook 直接呼叫 `python3`, 在 3.11 下能否存檔未實測.
  - `yt-dlp`, `node`, `npx`, `gh`, `ffmpeg`, `pdftotext` 與 `grok` CLI 已安裝; shell 環境有 `GEMINI_API_KEY` 與 `GOOGLE_API_KEY` (只檢查變數名稱).
- 評估方式: 只讀原始碼, 文件與 GitHub API, 沒有執行引擎.

## 相關參考 (References)

- 同 category: [agent-desktop-macos](agent-desktop-macos.md) (操作桌面 App), [web-design-guidelines](web-design-guidelines.md) (純文字規則, 不含 script). 本 skill 是其中唯一的對外研究工具, 附大型引擎與多個外部服務.
- [SKILL.md](https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/SKILL.md)
- [CONFIGURATION.md](https://github.com/mvanhorn/last30days-skill/blob/main/CONFIGURATION.md)
- [SECURITY.md](https://github.com/mvanhorn/last30days-skill/blob/main/SECURITY.md)
- [Issue #1813: skills.sh audit flags](https://github.com/mvanhorn/last30days-skill/issues/1813)
- [Issue #1823: X API backend returns 0 posts for multi-word topics](https://github.com/mvanhorn/last30days-skill/issues/1823)
- [v4.9.0 release notes](https://github.com/mvanhorn/last30days-skill/releases/tag/v4.9.0)
