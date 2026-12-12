# svg-scene-atlas

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/erwin50331/svg-scene-atlas · https://svg-scene-atlas.pages.dev |
| Type | `project` / `skill` |
| Author / License | `erwin50331` / 程式碼 `MIT`, 圖像與場景設計 `CC BY 4.0` (YouTube 導覽影片配樂除外) |
| Stats | `74 stars`, `12 forks`, `0 open issues`, last push `2026-12-04`, latest release `clips-v1` (`2026-11-25`, 202 assets) (2026-12-05 via GitHub API) |
| Noted | 2026-12-05 |
| Brief | 101 組單一 HTML 寬幅互動 SVG 動畫場景圖鑑, 並將製程打包為 `svg-scene-maker` Claude Skill |

## 摘要 (Summary)

`svg-scene-atlas` 是結合 101 組現成 SVG 動畫場景與 `svg-scene-maker` (`v1.2`) Claude Skill 的開源作品庫. 最大優勢在於將 "單一 HTML 零依賴交付", "`Web Audio` 即時合成配樂" 與 "`ShowStop` 表演優雅停止機制" 打包成可複用骨架與七份製程規範; 最大限制是場景為 55-465 KB 的單體 HTML 檔, 僅適合透過 `<iframe>` 嵌入或整檔改色使用, 且缺乏自動化視覺/DOM 驗收腳本 (實際運作效能與聽感 `未實測`). 相較同為 SVG 動畫的 [line-art-animation](line-art-animation.md) (提供 TypeScript primitives 與步態解算器, 專注墨線單一畫風) 與 [pixelfx](pixelfx.md) (提供程式化 canvas/WebGL 粒子與自動化 render/check CLI), 本專案更偏重 "可獨立開啟的寬幅觀光插畫場景與多元畫風規範". 建議 `採用 (作為視覺參考, 單頁 Hero 嵌入場景或動畫 Prompt/Checklist 靈感來源)`; 若要整合進前端元件庫或遊戲引擎則 `不採用`.

## 它是什麼 (What is it)

專案包含三個核心部分: 靜態圖鑑網站 (`index.html`, `assets/app.js`, `data/scenes.js`), 101 組獨立場景檔 (`scenes/` 與 `scenes/pure/`), 以及可獨立安裝的 Claude Skill (`skill/svg-scene-maker/`).

| 組成 | 關鍵檔案 | 核心機制 |
| --- | --- | --- |
| 靜態圖鑑網站 | `index.html`, `assets/app.js`, `data/scenes.js` | 依畫風/地區/標籤篩選 101 組場景, 內建 Prompt 複製器與動態靜音下載器 |
| 獨立場景 (完整/純插畫版) | `scenes/SC-*.html`, `tools/make-pure.py` | 固定 `viewBox="0 0 1600 600"`, `:root` 日夜雙色票自動混色, `make-pure.py` 注入 `#pure-art` CSS 隱藏控制列 |
| `svg-scene-maker` Skill | `skill/svg-scene-maker/SKILL.md`, `references/*.md`, `templates/scene-skeleton.html`, `tools/` | 定義 20 種畫風指南, 在地查證表, 物理步態, 和聲規則, 並提供 `showstop.js` 與 `scene-bgm.js` 模組 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 視覺架構與整合性 | 單一 HTML 雙擊即動, `:root` 集中色票, 支援 `prefers-reduced-motion` | 單檔中位數 133 KB, 無元件化/SDK API, 嵌入網頁只能用 `<iframe>` | 適合獨立展示或 `<iframe>` Hero, 不利前端元件整合 |
| 音效合成與表演控制 | 純 `Web Audio` 無音檔負擔, `ShowStop` 攔截排程與凍結殘影, 下載可拆音軌 | 101 場景覆蓋不均 (87 組有 `ShowStop`, 90 組有 BGM), 需點擊解鎖音訊 | 機制設計完整, 實聽品質與混音表現 `未實測` |
| Skill 規範與可移植性 | 七份 `references/` 把畫風, 步態, 和聲與五類驗收清單制度化 | 無自動化檢核 CLI, 14 份場景仍殘留外部 Google Fonts 連線 | 規範文件極具參考價值, 執行仍依賴人工與 AI 自檢 |
| 授權與交付彈性 | 程式碼 MIT + 圖像 CC BY 4.0 分離清晰, 另附 202 個 MP4/GIF 預錄檔 | CC BY 4.0 改作與商用須標註來源, 固定 8:3 寬幅限制版面彈性 | 授權友善透明, 跨格式交付選項充足 |

### 視覺架構與整合性

- 證據: `SKILL.md:50-55`, `templates/scene-skeleton.html:14-30`, `tools/make-pure.py:16-28`, `README.md:88-90`, `data/scenes.js:46`; 實測 101 份 `scenes/*.html` 總計 216,276 行, 單檔大小 55-465 KB (中位數 133 KB), 行數 1,016-2,981 行 (中位數 2,163 行). `STYLES` 定義 21 種風格, 實際於 `SCENES` 使用 19 種 (`文藝復興` 與 `金屬感科技風` 僅在 `STYLE_GUIDE` 有說明而無對應場景).
- 優勢: 所有場景色集中於 `:root` 的 `--*-day` / `--*-night` CSS 變數 (`SC-19-lisbon-tram-flat.html:33-100`), 搭配 `tools/make-pure.py` 一鍵產生無控制列的純插畫版 (`scenes/pure/`), 並全面要求支援 `prefers-reduced-motion`.
- 劣勢: 每組場景是完整的單體 HTML (JS 與 SVG 路徑硬編碼在同一個檔內, 非共用 library), 放入現有網站必須使用 `<iframe>` 並鎖定 `aspect-ratio: 8/3`; 加上高複雜度畫風使用 `feTurbulence` / `feDisplacementMap` 等 SVG 濾鏡 (`references/styles.md:53-55`), 在低階裝置上的實際 FPS `未實測` (`推論`: 大量濾鏡或 DOM 節點可能增加瀏覽器重繪負荷).
- 結論: 作為開箱即用的獨立寬幅插畫極為方便, 但若需要輕量化 bundle, 響應式非 8:3 比例或與 App 狀態連動, 架構上難以直接拆用.

### 音效合成與表演控制

- 證據: `references/sound.md:5-46`, `skill/svg-scene-maker/tools/scene-bgm.js:1-120`, `skill/svg-scene-maker/tools/showstop.js:1-120`, `assets/app.js:141-160`; 掃描 `scenes/*.html` 結果: `87` 份含 `showstop`, `90` 份含 `scene-bgm`, `88` 份使用 `AudioContext`.
- 優勢:
  - 聲音分 `sfxBus` 與 `musBus` (預設主音量 `0.64`) 經壓縮器輸出 (`references/sound.md:8-25`), 規範要求強拍落於和弦組成音, 鐘聲用整數倍泛音.
  - `showstop.js:26-120` 透過包裝 `setTimeout` / `setInterval`, 攔截 `AudioScheduledSourceNode.start/stop` 與 `AudioNode.connect`, 並在停止時複製凍結的 SVG (`ss-ghost`) 進行 `1.8s` 淡出, 解決互動表演中途打斷突兀的問題.
  - 下載頁 (`assets/app.js:156-160`) 可動態移除 `<script id="scene-bgm">` 或注入 `AudioContext` 靜音 wrapper (`#scene-mute`), 產出純畫面或無配樂檔案.
- 劣勢: 早期作品尚未全數套用新模組 (101 組中有 14 組缺少 `showstop`, 11 組缺少 `scene-bgm`); 受瀏覽器自動播放限制, 聲音須使用者點擊後才啟動 (`references/sound.md:18`); 實際合成音色與和聲品質 `未實測`.
- 結論: `showstop.js` 的排程攔截與残影淡出思路非常巧妙, 即使不用於 SVG 場景也值得單獨借鑑.

### Skill 規範與可移植性

- 證據: `skill/svg-scene-maker/SKILL.md:1-84`, `CHANGELOG.md:1-25`, `references/checklist.md:1-59`, `tools/showstop_inject.py:1-31`; 掃描 `scenes/*.html` 發現有 `14` 份含 `fonts.googleapis.com` `<link>` (例如 `scenes/SC-19-lisbon-tram-flat.html:8-9`).
- 優勢: `svg-scene-maker` (`v1.2`, MIT, 124 KB) 將視覺製程拆解為 7 份高密度參考文件, 涵蓋在地文化避雷 (`local-facts.md`), 步速與物理 (`show-and-motion.md`), 構圖比例 (`composition.md`) 與五類 37 項驗收清單 (`checklist.md`), 能顯著降低 LLM 生成 SVG 時常見的穿模, 錯位與通用素材拼貼問題 (`推論`).
- 劣勢: Skill 本身未附帶 headless browser 截圖或自動化驗證工具 (不像 `pixelfx` 提供 `tools/render.mjs` 與 `tools/check.mjs`), 驗收全靠人工在瀏覽器目視檢查 (`SKILL.md:46`); 此外 `SKILL.md:51` 與 `delivery.md:9` 要求不依賴外部字型與離線可用, 但 repo 內仍有 14 份場景引用 Google Fonts CDN, 規範與存量作品未完全一致.
- 結論: 作為指導 Claude 生成單頁互動 SVG 的規範文件相當成熟, 但若要確保高品質輸出仍需人工逐輪審查.

### 授權與交付彈性

- 證據: `LICENSE:1-21` (MIT), `LICENSE-ARTWORK.md:1-20` (CC BY 4.0), `README.md:151-155`, `assets/app.js:214-224`, GitHub Release `clips-v1` (202 assets, 2026-11-25).
- 優勢: 程式碼 (`MIT`) 與圖像設計 (`CC BY 4.0`) 分軌授權明確, 皆允許商用與改作; 除 HTML 外還預錄了 101 組 `1920x720` 約 25 秒含配樂 MP4 與 `800px` 8 秒無聲 GIF, 方便直接用於簡報, 文件或社群媒體.
- 劣勢: 若使用原創場景圖像設計 (含商用與改作), 依法須標註 "SVG 動畫圖鑑" 與網址; 僅 YouTube 導覽影片配樂受 Artlist 授權限制不可擷取 (`README.md:155`).
- 結論: 授權邊界清楚無模糊地帶, 跨媒介 (HTML / MP4 / GIF) 交付覆蓋率高.

## 細節 (Details)

- **規模統計 (2026-12-05 實測)**:
  - `scenes/*.html`: 101 檔 (14 MB), `scenes/pure/*.html`: 101 檔 (15 MB), `scenes/` 合計 29 MB, `thumbs/` 15 MB.
  - `data/scenes.js`: 101 筆場景, 51 個不重複 `region` 字串 (`README.md` 徽章標示 `47 regions` 與實際資料差 4 筆), `STYLES` 共 21 種 (實際有作品 19 種).
- **本機預覽圖鑑網站**:
  ```sh
  git clone --depth 1 https://github.com/erwin50331/svg-scene-atlas
  cd svg-scene-atlas && python3 -m http.server 8000
  ```
- **安裝 `svg-scene-maker` Skill**:
  - 下載 [svg-scene-maker.zip](https://github.com/erwin50331/svg-scene-atlas/raw/main/skill/svg-scene-maker.zip) 上傳至 Claude 設定, 或將 `skill/svg-scene-maker/` 複製至 `~/.claude/skills/svg-scene-maker/`.
- **本機現況**: 僅 clone 至 `/tmp/svg-scene-atlas` 靜態檢視, 尚未安裝 Skill 至本機.

## 相關參考 (References)

- 同目錄筆記: [line-art-animation](line-art-animation.md) (TypeScript library + 單一墨線手繪風格 SVG 動畫 skill), [pixelfx](pixelfx.md) (JS pixel art VFX library + 自動化 render/check 迭代 skill)
- Live Gallery: https://svg-scene-atlas.pages.dev
- GitHub Repo: https://github.com/erwin50331/svg-scene-atlas
- Release MP4 / GIF (`clips-v1`): https://github.com/erwin50331/svg-scene-atlas/releases/tag/clips-v1
