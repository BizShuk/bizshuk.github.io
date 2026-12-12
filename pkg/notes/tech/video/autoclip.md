# autoclip

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/zhouxiaoka/autoclip |
| Type | `project` |
| Author / License | zhouxiaoka (個人維護) / `MIT` |
| Stats | 22928 stars, 3085 forks, last commit 2026-12-07 (`main`), latest release `v1.7.0` (2026-12-07) (2026-12-07 via GitHub API) |
| Noted | 2026-12-07 |
| Brief | 把播客, 訪談, 課程與直播錄影等長片自動剪成多支短影音的本機工具, 一併產出字幕, 封面, 發布文案與 ZIP 發布包, 提供桌面 App, CLI 與 MCP server |

## 摘要 (Summary)

`autoclip` 是開源的 OpusClip 替代品: 輸入 YouTube / Bilibili 連結或本機長片, LLM 讀逐字稿挑出完整段落, 再由本機 FFmpeg 裁直式, 燒字幕並輸出各平台成片.
最大優勢是從長片到發布包一次做完, 而且有 `零 API key` 的 MCP 流程, 讓 Claude Code 自己選段, `autoclip` 只負責轉錄與渲染; 專案自測 1h43m 有字幕影片 7.5 分鐘出 10 支, 文字模型約 ¥0.09 (本筆記未實測).
最大限制有三個: 零 key 流程的直式裁切固定在畫面正中央, 沒有人臉追蹤; 一般流程預設在片尾加 1.8 秒 AutoClip 品牌動畫; 後端沒有登入機制, Docker 部署會把 API key 暴露給同網段.
適合有大量對白的長片批次拆短片; 不適合精修單支影片, 也不適合直接架成對外服務.
建議 `採用`, 範圍限本機 CLI / MCP, 鎖定版本並使用獨立資料目錄, 因為這條路徑不需要安裝未簽章的 App, 也不開網路埠. 與同類相比, [`video-use`](video-use.md) 是用對話把素材剪成一支精修片, [`openshot-qt`](openshot-qt.md) 是手動時間軸剪輯器, 本專案是一支長片拆成多支短片的量產管線.

## 它是什麼 (What is it)

它解決"長片裡哪幾段值得單獨發, 以及每段都要重做直式, 字幕, 封面與文案" 的重複工作.

| 階段 | 主要檔案 | 機制 |
| --- | --- | --- |
| 1. 匯入 | `backend/services/quick_output_runner.py` | 本機檔案, 或 HTTPS 的 YouTube / Bilibili 連結 (`yt-dlp`) |
| 2. 轉錄 | `backend/utils/speech_recognizer.py` | 有字幕就直接用; 否則走本機 Whisper / SenseVoice 或雲端 ASR |
| 3. 選段 | `backend/pipeline/clip_finder.py`, `quality.py` | 逐字稿整段送 LLM, 回傳起訖行號, 標題, 理由與分數, 再對齊字幕邊界並去重 |
| 4. 取景 | `backend/services/studio/framing.py` | 依鏡頭切換分段, 用 YuNet 找臉, 單人鏡頭裁切, 多人或投影片改為完整畫面加模糊背景 |
| 5. 包裝與渲染 | `backend/services/studio/render.py`, `packaging_html.py` | FFmpeg 燒字幕, HTML 模板疊層, 封面與文案 |
| 6. 交付 | `publish_kit.py`, `nle_export.py` | ZIP 發布包, 或匯出 Premiere, DaVinci Resolve, Final Cut Pro, 剪映, CapCut 專案 |

使用入口有三種: 桌面 App (Tauri, Apple Silicon macOS 與 Windows x64), CLI / MCP (`uvx autoclip-mcp`), Docker Web (FastAPI + Redis + Celery).

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 選段方式與成本 | 整份逐字稿一次判斷, 約一小時一個視窗; 專案自測每支長片文字模型費用 ¥0.02-0.20 | 選段主要依賴對白; 本機小模型的視窗縮到 20 分鐘以下; 初始標題固定用中文 | 對白型長片便宜且快, 低對白素材要另配視覺模型 |
| Agent 整合 | 20 個 MCP tools, 附 skill 與 `--json` CLI; 零 key 流程可用 Claude Code 自己選段 | 零 key 流程只有中央裁切; 缺 Whisper 時仍回 `ok: true` 但沒有逐字稿 | 整合度高, 零 key 流程要自己檢查輸出 |
| 隱私與安全邊界 | 剪輯與渲染在本機; `uvx` 安裝的版本沒有內建遙測 key | 桌面版遙測預設開啟; Docker 無登入且公開 API key, Redis 與 Flower | 本機 CLI / MCP 可用, Docker 只能放隔離網路 |
| 成片可用性 | 直式取景, 硬體編碼, 可匯出到剪輯軟體再修 | 片尾品牌動畫預設開啟; 仍有字幕不同步回報; 沒有繁體中文輸出設定 | 當初剪產生器使用, 發布前逐支檢查 |
| 發行與維護 | 更新極快, 測試多, 有 CI 建置與 SHA-256 | 安裝檔未經 Apple 公證; 單人維護; 版本變動頻繁 | 鎖版本使用, 優先走 PyPI |

### 選段方式與成本

- 證據: `backend/pipeline/clip_finder.py:1-18, 41-44, 72-77, 239-251, 269-290`, `docs/COST_PER_VIDEO.md:3-12, 18-22`.
- 優勢: 舊流程把逐字稿切成 5000 字小塊再跑四步, 新流程改為整段一次判斷, 雲端模型視窗為 60 分鐘或 70,000 字元, 重疊 4 分鐘. Prompt 明確要求每段是完整問答, 不停在半句話, 也不帶進下一題. 專案自測 (2026-10-01, Apple Silicon, `qwen-plus`): 1h43m 英文影片有作者字幕, 7.5 分鐘出 10 支, ¥0.09; 2h52m 中文影片無字幕, 29.5 分鐘出 10 支, ¥0.20, 其中本機 Whisper 佔 23 分鐘.
- 劣勢: 上述費用只含文字模型, 雲端 ASR, 視覺模型與 AI 生圖另計, 且素材與設定各不相同, 文件自己註明不能當成統一測速. 使用本機模型時視窗縮為 20 分鐘 / 12,000 字元, Ollama context 低於 16,384 時再縮小, 因此跨段比較能力較弱 (推論). 選段 prompt 要求標題一律用中文寫.
- 結論: 瓶頸在轉錄, 不在選段; 先備好字幕檔 (`--srt`) 效益最大.

### Agent 整合

- 證據: `backend/mcp_server.py:80-145, 222-284, 585-622, 685-688, 757-760`, `backend/services/zero_key_pipeline.py:145-169, 299-325, 413-452`, `backend/services/studio/framing.py:488-495`, `backend/services/studio/jobs.py:1842-1848`, `backend/utils/speech_recognizer.py:1571-1574`, `skills/autoclip/SKILL.md`.
- 優勢: MCP server 共 20 個 tools (18 個固定, 加上預設開啟的 `cancel_job` 與 `list_styles`; 其中 7 個標為 deprecated). `start_quick_output` 立即回傳 `project_id`, 之後依 `poll_after_sec` 輪詢. 零 key 流程分兩步: `prepare_media` 下載並轉錄, Agent 讀字幕決定 `start` / `end` / `title`, 再由 `render_from_plan` 渲染, 兩步都不呼叫 LLM. Bilibili 投稿工具預設 `visibility="private"`.
- 劣勢:
  - `render_from_plan` 建立直式草稿時只設 `layout="crop"`, 沒有呼叫人臉取景, 裁切位置停在預設的 `crop_x=0.5`. 說話者坐在畫面左右側時會被切掉 (推論, 未實測). 一般流程 `start_quick_output` 才有說話者追蹤.
  - 轉錄失敗時例外只寫 debug log, `prepare_media` 仍回傳 `ok: true`, 但 `srt_path` 為空, `cue_count` 為 0. `faster-whisper` 不在套件相依清單內, 用 `uvx` 執行且影片沒有字幕時容易遇到.
  - 零 key 流程的轉錄使用 `method="auto"`; 如果同一資料目錄已設定雲端 ASR, 音訊會上傳, 結果仍標成 `whisper_local`.
  - `transcript_preview` 只回傳前 120 句, Agent 要自己讀 `srt_path` 才看得到全文.
  - Tool 說明與 skill 全為簡體中文, 未指定平台時預設 `douyin`.
- 結論: 用 Claude Code 選段可行, 呼叫後要檢查 `transcription_engine` 與 `cue_count`, 並把素材限制在主體置中的畫面.

### 隱私與安全邊界

- 證據: `docs/PRIVACY.en.md:8, 18-20, 27-53`, `backend/services/studio/qa/telemetry.py:32-37, 50-65`, `src-tauri/src/backend_manager.rs:126-132`, `backend/core/local_origin_guard.py:1-14`, `backend/app_factory.py:87-89`, `backend/api/v1/settings.py:420-439, 634-685`, `docker-compose.yml:7-8, 27-29, 142-143`, `Dockerfile:115`, `docs/DOCKER.en.md:42`.
- 優勢: 影片留在本機, 雲端模型只收到字幕文字, 開啟視覺分析時才送抽樣畫面. 搭配 Ollama / LM Studio 與本機 ASR 可以離線分析. PostHog key 在建置桌面版時才編入, Python 套件只讀環境變數, 因此 `uvx` 版本在沒有設定該變數時不送遙測. 桌面模式只接受 `127.0.0.1` / `localhost` 的 Host, 並檢查寫入請求的來源.
- 劣勢:
  - 桌面版的 PostHog 使用統計與 Sentry 當機回報預設開啟, 資料存放在美國, 可在 Settings -> App 關閉. 隱私政策自己標明是待法務審閱的草稿.
  - App 內送出的回饋文字會公開成 GitHub Issue 或 Discussion.
  - 原始碼註解直接寫明後端沒有登入機制. `GET` 設定端點會回傳 `settings.json` 內的明文 API key. Docker 版監聽 `0.0.0.0:8000`, 並對外發布 3000, 8000, 6379 (Redis 無密碼) 與 5555 (Flower), 同網段任何人都能連 (依設定檔判讀, 未實測).
- 結論: 本機 CLI / MCP 的資料外流面最小. Docker 版要先把 ports 綁到 `127.0.0.1`, 或放在有驗證的 reverse proxy 後面.

### 成片可用性

- 證據: `backend/services/output_branding.py:1-6, 27, 34-52`, `backend/services/studio/jobs.py:67-69, 2437`, `backend/services/studio/models.py:308`, `backend/services/studio/framing.py:1-24`, `backend/services/video_encoder.py:1-7, 101-102`, `backend/services/studio/nle_export.py:1-9`, `backend/services/platform_strategy.py:38, 109-144`, `docs/research/2026-10-what-drives-views/article-en.md`, issues [#911](https://github.com/zhouxiaoka/autoclip/issues/911), [#923](https://github.com/zhouxiaoka/autoclip/issues/923), [#937](https://github.com/zhouxiaoka/autoclip/issues/937), [#946](https://github.com/zhouxiaoka/autoclip/issues/946).
- 優勢: 取景以鏡頭為單位, 說話者切換時平滑移動, 多人或投影片改為完整畫面. macOS 使用 VideoToolbox 硬體編碼, 失敗時退回 `libx264`. 可匯出 5 種剪輯軟體專案, 自動結果還能手動修.
- 劣勢:
  - 一般流程預設附加 1.8 秒 AutoClip 片尾, 已有使用者抱怨是浮水印 (#911, #923). 可在匯入畫面關閉; CLI / MCP 沒有對應參數, 要在資料目錄放 `output-branding.json`, 內容為 `{"enabled": false}`. 零 key 流程預設不加片尾.
  - `v1.7.0` 仍有字幕早於說話者的回報 (#946).
  - 平台語言只有 `zh` 與 `en` 兩種, 原始碼搜尋不到簡繁轉換, 繁體中文輸出要自備 `.srt` 或事後轉換 (推論).
  - 專案自己分析 158 支短片的結論是: 片段內容與起點比模板和特效更能預測觀看數, 因此大量模板的實際效益有限 (推論, 樣本由專案團隊自選).
- 結論: 適合快速產生候選片段, 每支發布前要人工看過字幕同步與裁切.

### 發行與維護

- 證據: GitHub API (2026-12-07: releases `v1.6.3` 至 `v1.7.0` 共 8 版, 2026-11-28 至 2026-12-07; 2026-11-07 起約 535 commits; 10 個 open issues, 221 個 closed issues), `CODE_SIGNING.md`, [#119](https://github.com/zhouxiaoka/autoclip/issues/119), `README.md:308, 520`, `pyproject.toml`, PyPI JSON API.
- 優勢: 十天內發布 8 版, 問題處理快. Repo 內約 581 個測試檔 (依檔名計算, 未執行). 安裝檔由 GitHub Actions 建置並附 SHA-256. PyPI 上的 `autoclip-mcp` 與 release 同為 `1.7.0`, 相依套件全部鎖定版本.
- 劣勢: macOS 版沒有 Apple 公證, 首次開啟要移除 quarantine 屬性或手動放行. README 說明由一人維護, 不提供即時支援; commit 以作者 (1496) 與 `cursoragent` (290) 為主. 更新頻率高, 行為也容易跟著變. Whisper, OpenCV 與 Playwright 等元件在需要時才安裝到資料目錄, 首次執行需要網路.
- 結論: 固定版本號, 升級前用同一支影片比對輸出.

## 細節 (Details)

- 本機現況 (2026-12-07): Apple M4 / 16 GB, 已有 `uv`, `ffmpeg 9.1`, `yt-dlp`, Google Chrome 與 Python 3.11.14; 未安裝 AutoClip, `faster-whisper` 未安裝, Ollama 已安裝但服務沒有啟動.
- 系統需求: `pyproject.toml` 要求 Python `>=3.11`, README 寫 3.10+, 以前者為準.
- 下載大小: macOS `.dmg` 約 207 MB, Windows 安裝檔約 215 MB, PyPI wheel 約 27.6 MB (不含相依套件與模型).
- 建議的試用方式 (未執行):

  ```bash
  # MCP: 鎖定版本, 加入本機 Whisper, 使用獨立資料目錄
  claude mcp add autoclip -e AUTOCLIP_DATA_DIR="$HOME/autoclip-demo" -- \
    uvx --python 3.11 --with faster-whisper autoclip-mcp==1.7.0

  # 一般流程關閉片尾品牌動畫
  mkdir -p "$HOME/autoclip-demo"
  echo '{"enabled": false}' > "$HOME/autoclip-demo/output-branding.json"

  # CLI: 已有字幕時最快, 需要先設定模型
  AUTOCLIP_DATA_DIR="$HOME/autoclip-demo" \
    uvx --python 3.11 --from autoclip-mcp==1.7.0 \
    autoclip produce talk.mp4 --srt talk.srt --platform youtube_shorts --json
  ```

- 支援平台 ID: `tiktok`, `youtube_shorts`, `instagram_reels`, `youtube_long` (至少 180 秒), `douyin`, `xiaohongshu`, `bilibili`.
- CLI / MCP 未指定模板時使用 `classic`, 桌面版預設 `editorial`, 同一支影片從兩個入口產出的外觀會不同.
- 處理他人影片前要自行確認授權; 工具只負責下載與剪輯.

## 相關參考 (References)

- 同類筆記: [`video-use.md`](video-use.md) (對話式剪輯 skill, 把素材剪成一支成片) · [`openshot-qt.md`](openshot-qt.md) (桌面時間軸剪輯器與 JSON-RPC CLI)
- 官方: [autoclip.tv](https://autoclip.tv/en/) · [docs.autoclip.tv](https://docs.autoclip.tv) · [MCP 指南](https://github.com/zhouxiaoka/autoclip/blob/main/docs/MCP.en.md) · [隱私政策](https://github.com/zhouxiaoka/autoclip/blob/main/docs/PRIVACY.en.md)
- 成本與時間紀錄: [COST_PER_VIDEO.md](https://github.com/zhouxiaoka/autoclip/blob/main/docs/COST_PER_VIDEO.md)
- 研究筆記: [Pick the moment, not the effect](https://github.com/zhouxiaoka/autoclip/blob/main/docs/research/2026-10-what-drives-views/article-en.md)
- 已知問題: [#96](https://github.com/zhouxiaoka/autoclip/issues/96)
