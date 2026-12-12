# ffmpeg-skill

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/kajisho5/ffmpeg-skill |
| Type | `skill` |
| Author / License | `kajisho5` / `MIT` |
| Stats | 16,100 stars (`16.1k`), 1,200 forks (`1.2k`), 25 watching, 10 open issues, 5 open PRs, 1,147 commits, `v4.40.11` (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 專為 Coding Agents 設計的本機影片剪輯引擎, 提供 41 個具機讀契約 (`contract --json`) 與自動驗證機制的 FFmpeg 工具及 MCP Server |

## 摘要 (Summary)

`ffmpeg-skill` 是一套「只靠本機 FFmpeg + Python 標準庫」運作的 Agent 影片剪輯引擎 (零雲端上傳, 零 API Key). 最大優勢是解決 Agent 直接拼裝 `ffmpeg` 指令時常盲猜參數的問題——透過 `probe -> edit -> check -> verify` 固定流程, 41 個具型別參數的 Python 工具與 `contract --json` 機讀契約 (兼 MCP Server), 並在輸出後自動用 `ffprobe` 與 contact sheet 驗證結果; 最大限制是它只負責「動手剪輯與量測」, 不負責決定亮點或腳本創意. 極適合`需處理本地/隱私影片的自動剪輯, 字幕燒錄, 靜音刪除與多平台規格輸出` (`強烈建議採用`).

## 它是什麼 (What is it)

讓 Claude Code, Cursor, Codex 等 Agent 安全且可驗證地操作本機 FFmpeg, 不再透過自由字串組裝高風險的 shell filter graph:

| 元件 / 機制 | 說明 |
| --- | --- |
| 41 個型別化工具 (`scripts/`) | 涵蓋剪輯 (`cut.py`), 靜音刪除 (`silence.py`), 裁切縮放 (`fit.py`), 卡拉 OK 字幕 (`caption.py`), 響度標準化 (`loudness.py`), HDR->SDR, 多機位同步等 |
| SPEC 機讀契約與 MCP (`mcp/`) | 由 `argparse` 執行期自動推導 `input_schema` (`contract --json`), 預設 MCP `tools/list` 暴露 12 個核心工具 (`FFMPEG_SKILL_MCP_FULL=1` 可開全部 41 個) |
| 多平台交付模板 (`templates/`) | 內建 `tiktok`, `reels`, `shorts`, `youtube`, `x`, `linkedin`, `facebook` 安全區域與響度 (`-14 LUFS`) 預設, 並支援匯出 Final Cut Pro 7 XML |
| 本機 Review Page (`_review.py`) | 產出單一離線 HTML 檢視頁, 含手機安全區預覽, 時間軸與一鍵複製修改指令 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 安全邊界與輸出驗證 | 禁止覆寫來源檔, 無 shell string 拼接, 輸出後自動 probe + 截圖檢查 | `未 clone 原始碼逐行檢視` 所有 41 支腳本邊界條件 | 工程嚴謹度遠高於一般 prompt skill |
| 相依性與隱私 | 純 Python 標準庫, 零雲端/API key; 字幕可選本機 `parakeet-mlx` / `faster-whisper` | 依賴本機完整版 `ffmpeg` (需含 `subtitles` / `libvidstab` 等濾鏡) | 完全離線且對 macOS MLX 友善 |
| 跨 Agent 與生態系整合 | 支援 Claude/Cursor/Codex/Gemini CLI (`gemini-extension.json`) + MCP + `npx` | 定位為純執行引擎, 亮點判斷與敘事規劃需搭配上層 agent | 適合作為底層影片處理基礎設施 |
| 維護與測試紀律 | 1,147 commits, CI 實測 FFmpeg `6.1`/`7.1`/`8`/`9`, 含 Fuzz 與 OpenSSF Scorecard | 版本迭代極快 (`v4.40.11`), 需手動重跑 `npx ffmpeg-skill` 更新本機副本 | 高度成熟且積極維護 |

### 安全邊界與輸出驗證

- 證據: GitHub README (2026-12-12) 說明「Nothing runs through a shell; no filter graph is accepted from the caller」, 且輸出路徑若撞名輸入檔會直接拒絕, 覆寫需顯式 `--overwrite`; 專案亦包含 `.clusterfuzzlite/`, `.snyk` 與 `fuzz/`.
- 優勢: 從架構上杜絕 AI 寫錯 `-y` 蓋掉原始檔或注入不合法 FFmpeg 參數的風險, 且每步執行後皆會比對時長, 影格率與音訊軌.
- 劣勢: `未 clone 原始碼逐行檢視` 個別腳本實作; 若本機 Homebrew `ffmpeg` 缺少 `libass`/`subtitles`, `doctor` 會回報部分工具不可用.
- 結論: `目前市面上最嚴謹的 Agent 本機 FFmpeg 封裝`.

### 相依性與隱私

- 證據: README (2026-12-12) 指出核心僅需 `Python 3.10+` 標準庫與 `ffmpeg`/`ffprobe`; 可選 ASR 支援 `parakeet-mlx`, `faster-whisper`, `openai-whisper`, `whisper.cpp`, 音訊不上傳雲端.
- 優勢: 支援 Apple Silicon 的 `parakeet-mlx`, 非常契合 macOS 本機工作流, 且完全無需付費 API.
- 劣勢: 初次啟用 `--transcribe` 會從 Hugging Face 下載語音辨識模型權重 (`推論` 需預留磁碟空間與網路下載).
- 結論: 隱私與離線表現滿分.

### 跨 Agent 與生態系整合

- 證據: Repo 根目錄含 `.claude-plugin`, `.cursor-plugin`, `.codex-plugin`, `.agents/plugins`, `gemini-extension.json`, `glama.json`, `server.json` 與 `SKILL.md` (2026-12-12).
- 優勢: 幾乎所有主流 Coding Agent 與 MCP 客戶端皆開箱支援; `doctor --json` 與 `contract --json` 方便其他自動化管線串接.
- 劣勢: 若需要「自動找訪談精彩片段」, 本專案只提供工具不提供策略大腦, 需由使用者或上層 Agent 下指令.
- 結論: 最佳「手腳型」影音基礎工具.

## 細節 (Details)

- **安裝與環境檢查**:
  ```sh
  npx ffmpeg-skill setup
  npx ffmpeg-skill doctor
  ```
- **單獨安裝 Skill (不裝 FFmpeg)**:
  ```sh
  npx ffmpeg-skill --no-ffmpeg
  ```
- **環境變數**: `FFMPEG_SKILL_MCP_FULL=1` (列出全部 41 個 MCP tool), `FFMPEG_SKILL_ASR_ENGINE` / `FFMPEG_SKILL_ASR_MODEL` (指定本機語音辨識引擎).
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [autoclip](autoclip.md) — 專攻長影片自動挑亮點切片與桌面 UI 的開源工具
- [hyperframes](hyperframes.md) — HTML/GSAP 程式化影片合成與編輯工作台
- [GitHub Repository: kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)
