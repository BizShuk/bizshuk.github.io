# hyperframes

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/heygen-com/hyperframes |
| Type | `video` |
| Author / License | HeyGen (`heygen-com`) / `Apache-2.0` |
| Stats | 98,900 stars (`98.9k`), 9,500 forks (`9.5k`) (2026-12-12 via Google Search / GitHub) |
| Noted | 2026-12-12 |
| Brief | HeyGen 開源的「HTML 寫動畫, 渲染成 MP4」AI 影片編輯器與 Agent Skills 套件, 內建 ~450 個可編輯元件積木與 Studio 桌面/網頁版 |

## 摘要 (Summary)

`heygen-com/hyperframes` (`98.9k` stars, Apache-2.0, `https://hyperframes.studio`) 是 HeyGen 推出的開源 AI 影片編輯架構, 主打「**Write HTML, render MP4**」: 讓 Coding Agent 或開發者撰寫 HTML + 可定位 (seekable) 動畫 (GSAP 等), 再透過 Chrome Headless 與 FFmpeg 渲染成正式 MP4 影片. 專案同時提供瀏覽器/桌面版免費 **HyperFrames Studio** 與支援 Claude Code, Codex, Cursor, Gemini CLI 的 `9` 個核心 Skills (`npx skills add heygen-com/hyperframes`), 並附帶 `/hyperframes-registry` 約 `450` 個現成可編輯模組 (轉場、字幕、動態字體、圖表、地圖、3D、運鏡). 若只用本機 FFmpeg 與自由素材完全免費; 若需呼叫 HeyGen 雲端 AI 影片/配音/音樂模型 (HeyGen Video 1, Seedance 2.5, Lyria 3 Pro), 則採額度計費 (新網頁帳號贈 `20,000` 點, Pro `$25/月` 含 `25,000` 點).

## 它是什麼 (What is it)

結合「程式化排版渲染」與「多模態媒體生成」的影片生產系統, 包含三種使用入口:
1. **HyperFrames Studio (Web / Mac / Windows / Linux App)**: 免寫程式, 透過自然語言對談與現成素材剪輯/重製影片.
2. **CLI + 9 個核心 Skills (`npx skills add heygen-com/hyperframes`)**: 教導 Coding Agent 依循「規劃 -> 寫有效 HTML -> 接可定位動畫 -> 加媒體 -> Lint -> 預覽 -> 渲染 MP4」迴圈.
3. **~450 個可編輯元件庫 (`/hyperframes-registry`)**: 包含轉場、疊層、標題、動態排版、字幕、圖表、地圖與 3D 運鏡積木, 避免從零手刻動畫.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 程式化影片與設計可控性 | HTML/CSS/GSAP 精準控制排版與動態, 且有 ~450 個元件可直接改 | 寫實真人攝影與複雜物理光影仍需依賴外部生成影片素材 | 知識型影片、產品 Demo 與動態字卡極強 |
| 成本結構與平台鎖定 | Apache-2.0 開源, HTML->Chrome->FFmpeg 可純本機免費執行 | `/media-use` 整合的雲端生成模型需耗費 HeyGen 點數 (`$25/月` Pro) | 可依需求自由切換純本機免費或雲端 AI 生成 |
| 社群擴展與安全 | 支援 `hyperframes-community-skills` (如 3D 字幕、Vox 拼貼風) | 官方明確提醒社群技能「community-maintained, review before use」; `未 clone 原始碼逐行檢視` | 核心 9 技能可直接用, 社群技能須先審查 |

### 程式化影片與設計可控性

- 證據: GitHub README (2026-12-12) 說明 Core Skills 包含 `/hyperframes`、`/hyperframes-cli`、`/hyperframes-registry` (~450 blocks)、`/media-use`、`/reverse-any-video` 等 `9` 個核心技能, 完整覆蓋規劃、Lint 與渲染迴圈.
- 優勢: 比傳統非線性剪輯軟體更容易用 Coding Agent 大量批量產出一致視覺規格的片頭、字幕與數據動畫.
- 劣勢: 對長片剪輯與細膩音訊混音來說, 仍不如傳統剪輯軟體直覺 (`推論`).
- 結論: `AI 時代程式化動態圖形與產品宣傳片最強開源底座之一`.

### 成本結構與平台鎖定

- 證據: README 說明 Studio 免費方案於新網頁帳號提供一次性 `20,000` 點數, Pro 為每月 `$25` 含 `25,000` 點數; `/media-use` 明確標註可「with HeyGen or free local tools」取得與混合媒體.
- 優勢: 渲染管線完全開源在本地執行, 不會因為沒續費就無法匯出自己寫的 HTML 專案.
- 劣勢: 若重度依賴 HeyGen Video 1 / Seedance 2.5 等雲端生成模型, 商業用量需額外估算點數成本 (`推論`).
- 結論: 渲染自由度高, 商用付費邊界透明.

## 細節 (Details)

- **官方網站**: https://hyperframes.studio
- **安裝 Core Skills**:
  ```sh
  npx skills add heygen-com/hyperframes
  # 或於腳本/CI 免互動直接更新全部 9 個核心技能
  npx hyperframes skills update
  ```
- **代表性社群技能 (使用前請先審查)**: `camera-3d-captions`, `vox-explainer`, `p5-paint-animation`, `prod-by-claude`, `session-story`, `day-in-my-life`.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [ffmpeg-skill](ffmpeg-skill.md) — 專注於命令列 FFmpeg 轉檔、裁切與濾鏡處理的影片 Skill
- [autoclip](autoclip.md) — AI 影片切片與亮點提取工具
- [GitHub Repository: heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
