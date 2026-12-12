# lemo-opuscar

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/lemomo-ai/lemo-opuscar |
| Type | `skill` |
| Author / License | Lemomo (`SecondFirst Pty Ltd`) / 含 `REUSE.toml` 與 `LICENSES/` (商業授權條款另列於 `LICENSE`, 詳見 repo) |
| Stats | 28,700 stars (`28.7k`), 3,800 forks (`3.8k`), 136 watching, 4 open issues, 19 open PRs, 151 commits (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 以程式碼逐幀繪製短片的 Claude Code 影片風格工具箱, 內建 15 大類共 99 種風格與自訂風格工作流 |

## 摘要 (Summary)

`lemo-opuscar` (Lemo-Opuscar 2.0.0) 是為 Claude Code 打造的「程式碼製片」技能庫, 內建 `99` 種電影/動畫風格 (涵蓋紀錄片, 水墨, 版畫, 建築藍圖, 80 年代賽璐珞動畫, Pixel RPG 等 15 個分類), 完全不依賴影片生成模型或圖庫素材, 而是由 Agent 撰寫 Canvas / WebGL 逐幀渲染並搭配 TTS 旁白與免費音色庫配樂. 最大優勢是風格確定性極高且支援 5 步驟客製化 `MY-STYLES.md` (保存於 `~/lemo-my-styles/`)；最大限制是高度依賴高階 Claude 模型 (`/effort high`) 且單支影片耗時 `30–60` 分鐘與大量 Token. 適合`需要固定美術風格的解說/概念短片` (`有條件採用`; 若需快速剪輯實拍素材則改用 `ffmpeg-skill` 或 `hyperframes`).

## 它是什麼 (What is it)

解決影片生成模型難以精準控制構圖, 字幕與一致畫風的問題, 讓 Agent 讀取三份核心指南後充當小型製片工作室:

| 檔案 / 元件 | 核心職責 |
| --- | --- |
| `DIRECTOR.md` | 導演規範: 敘事節奏, 聲音, 鏡頭語法, 表演與自我檢查 |
| `TECHNIQUE.md` | 製片技術: Canvas / WebGL 逐幀渲染, TTS 旁白, 配樂與混音 |
| `styles/<style>/STYLE.md` | 99 種預設風格各自的視覺規則與可看成片範例 (`DEMO.md`) |
| `MY-STYLES.md` | 5 步驟改編現有風格或從零建立品牌專屬風格, 存於 `~/lemo-my-styles/` |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 視覺可控性與風格豐富度 | 99 種風格涵蓋 15 類, 逐幀程式碼渲染零抽卡隨機性 | 其中 3 種漫畫/閃字風格 (`✦`) 仍需外部生圖工具輔助 | 風格庫深度遠勝一般模板 |
| 模型與運算成本 | 無需昂貴影片生成 API 訂閱 (僅需本機 Node/FFmpeg/Python) | 官方明言需 Claude Fable/Opus/Sonnet 且單片需 `30–60` 分鐘與大量 Token | Token 成本高, 非即時產出 |
| 自訂風格與擴充性 | 支援將現有風格拆成「可改/改性格/不可改」三層並並排對照預覽 | `未 clone 原始碼逐行檢視`, 本機腳本除錯依賴較多環境套件 | 品牌客製流程設計嚴謹 |
| 授權與維護活躍度 | 151 commits 且社群熱度高 (`28.7k` stars), 具 `REUSE.toml` 規範 | 含商業授權限制條款 (`LICENSES/` 與 `LICENSE`), 商用前須核對 | 個人創作安全, 商用須審閱授權 |

### 視覺可控性與風格豐富度

- 證據: GitHub README (2026-12-12) 列出 15 大類 99 種風格, 預設輸出 `1920×1080` @ `24 fps` (部分風格 `30 fps`), 支援 `1080×1920` 直式影片.
- 優勢: 每種風格皆附 `STYLE.md` 與程式實作的 Demo 短片, 畫面文字與時間軸由程式精準控制, 不會出現影片模型的文字亂碼問題.
- 劣勢: 標記 `✦` 的 3 種風格 (`Manga Panels`, `Text Flash Cuts`, `Comic History Cartoon`) 需額外搭配生圖工具; `未 clone 原始碼逐行檢視` 個別渲染腳本品質.
- 結論: `極適合概念動畫, 科普解說與風格化短片`.

### 模型與運算成本

- 證據: README `Important` 與 `Before you start` 段落 (2026-12-12) 註明「Built for Claude」「set effort to high」「takes an agent about 30–60 minutes and a fair amount of tokens」.
- 優勢: 不需付費給 Runway / Kling / HeyGen 等影片生成平台, 所有渲染與混音在本機執行.
- 劣勢: 執行時間長且 Token 消耗高; 官方明確警告其他模型可能無法忠實還原風格.
- 結論: 適合重品質的單支作品製作, 不適合高頻低成本量產.

### 自訂風格與擴充性

- 證據: README `Make a style your own` 與 `MY-STYLES.md` 流程 (2026-12-12): 先看單幀並排對比, 再產出 `15–30` 秒 Demo 確認後才寫入 `~/lemo-my-styles/<name>/`.
- 優勢: 升級或重裝套件庫不會覆蓋 `~/lemo-my-styles/`, 且會提示是否將上游修復合併進自訂副本.
- 劣勢: 需同時準備 `Node 20+`, `ffmpeg 7+` (Ubuntu 24.04 內建 `6.1` 不敷使用需靜態編譯版) 與 `Python 3.11+` (`uv`).
- 結論: 環境門檻中等, 但長期維護自訂風格庫的體驗良好.

## 細節 (Details)

- **Claude Code 安裝**:
  ```sh
  claude plugin marketplace add lemomo-ai/lemo-opuscar
  claude plugin install lemo-opuscar@lemolab
  ```
- **其他 Agent**: 複製 `plugin/skills/lemo-opuscar/` 至對應 skills 目錄, 首次執行會下載共用資產至 `~/lemo-opuscar`.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [hyperframes](hyperframes.md) — HeyGen 開源 HTML/GSAP 影片編輯器與 9 個核心 skills, 較偏實拍剪輯與商業產品 Demo
- [ffmpeg-skill](ffmpeg-skill.md) — 本機 41 個 FFmpeg 工具與 MCP server, 專攻實拍素材剪輯與轉檔
- [GitHub Repository: lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar)
