# ai-pose-gallery-zh

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/anhao/ai-pose-gallery-zh |
| Type | `project` |
| Author / License | Anhao (維護與中文化, 原圖庫作者 ギア `@giaaibusi` & たきAI `@taki_auto`) / 程式碼 `MIT`, 圖庫素材`禁止商用` (`LICENSE:1-14`) |
| Stats | 10,468 stars, 2,714 forks, 22 open issues, last push `2026-11-25` (2026-12-12 via GitHub API) |
| Noted | 2026-12-12 |
| Brief | 三合一 AI 角色參考圖庫 (姿勢 / 服装 / 人像), 整合多模型生圖工作台, ComfyUI 原生節點與 Agent Skills |

## 摘要 (Summary)

`ai-pose-gallery-zh` 將日文三大 AI 繪圖參考站整合成單一靜態 Web Studio, ComfyUI 原生插件與 9 個 Agent Skills, 合計索引 `6,162` 筆資料與 `12,022` 張本地圖片 (`1.16 GB` repo). 最大優勢是離線可用, 結構化 `人像 + 服裝 + 姿勢(含 Depth)` 三合一拼圖工作流與零第三方 gateway 直連 6 大生圖後端; 最大限制是**圖庫素材明確禁止商業用途**且 repo 體積龐大. 適合`個人學習, 分鏡與非商業創作` (`採用` 作為本機參考庫或 ComfyUI 節點; 若需商業產品整合或輕量部署則`不採用`其圖庫).

## 它是什麼 (What is it)

解決原始日文參考站分散, 僅日文檢索且缺乏生圖工作流整合的問題. 同一套資料同時驅動三種使用介面:

| 介面 | 入口 / 實作 | 核心用途 |
| --- | --- | --- |
| Web Studio | `src/` + `worker.ts` + `functions/api/proxy.ts` | 瀏覽 3 大圖庫, Canvas 合成 `1800x1200` 三合一參考拼圖, 直連雲端/本機生圖並存於 IndexedDB |
| ComfyUI 插件 | `__init__.py` + `comfyui_plugin/nodes.py` | 4 個原生節點 (`Pose`, `Costume`, `Portrait`, `3-in-1 Recipe`), 支援 `use_depth` 切換 Depth Map |
| Agent Skills | `skills/` (9 個 `SKILL.md` 目錄) | 讓 AI Agent 依 `references/catalog.csv` 查表取得 `../../img/` 相對路徑作為生圖姿勢/服裝參考 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 授權與素材版權邊界 | 程式碼與腳本為 MIT, 授權聲明透明 | 圖庫圖片與原始資料歸原作者, 明確禁止商用 | 僅限個人非商業用途 |
| 部署成本與 Repo 體積 | 靜態資產 + Worker CORS proxy, 無需 DB | Repo 約 `1.16 GB`, 受限 Cloudflare 單檔上限 | 適合本機或自管物件儲存 |
| AI 生圖與工作台架構 | 直連 6 大後端無中間商抽成, 有白名單 proxy | API Key 存於瀏覽器端, 依賴前端組裝邏輯 | 直連控管佳, 優於多層 gateway |
| ComfyUI 與 Skills 可攜性 | 零額外 Python 相依, 附 9 個標準 `SKILL.md` | Skills 強綁定 repo 內 `../../img/` 實體圖檔 | ComfyUI 最實用; Skills 需整包 clone |

### 授權與素材版權邊界

- 證據: `LICENSE:5-14` (`"本协议仅适用于本仓库中的源代码... 上述素材不适用本 MIT 协议，不得用于商业用途"`); GitHub API 回傳 `license: NOASSERTION` (2026-12-12).
- 優勢: 作者在 `LICENSE` 首段即明確切割程式碼 (`MIT`) 與爬取彙整的圖庫素材版權, 並註明 ギア (`@giaaibusi`) 與 CharaDB (`@taki_auto`) 來源規則, 降低誤用風險.
- 劣勢: `img/`, `thumbs/` 與原始 `data/*.json` 不適用 MIT, 無法作為商業 SaaS 素材庫或二次打包販售; 含 18+ 成人向姿勢分類 (`pose-reference-sexy`, `pose-reference-couple`), 雖預設 SFW 鎖定但仍需自行把關平台合規性.
- 結論: `個人研究與內部測試安全`, 商業專案不可直接內嵌其圖庫.

### 部署成本與 Repo 體積

- 證據: GitHub API `size: 1163335` KB (~`1.16 GB`, 2026-12-12); `.assetsignore:1-2` 指出 `.git` pack 檔達數億位元組會觸發 Cloudflare `25 MiB` 單檔限制; `functions/api/proxy.ts:19-25,65` 設預設 5 域名白名單與 `10 MiB` body 上限; `worker.ts:14-25` 路由 `/api/proxy` 與 `ASSETS`.
- 優勢: 純靜態前端 + Cloudflare Workers 單一 proxy endpoint, 零後端資料庫維運; `proxy.ts:27-62` 實作 domain allowlist 支援 wildcard 子網域與串流 body 大小限制, 比開放式 CORS proxy 安全.
- 劣勢: `1.16 GB` 靜態檔與 `12,022` 張圖導致 `git clone` 沉重, 若要 fork 部署必須依賴 `.assetsignore` 排除 `.git` 與原始碼才能避開平台檔案限制; 另 `1,320` 筆動漫服裝與 `440` 筆 CharaDB 採外部熱鏈, 依賴原站可用性.
- 結論: 建議用 `git clone --depth 1` 或只取 ComfyUI 插件所需目錄, 不建議隨意 fork 全量託管.

### AI 生圖與工作台架構

- 證據: `src/services/aiGenerator.ts:274` (`stitchRecipeCanvas`), `aiGenerator.ts:1557-1894` 實作 `gpt`, `gemini`, `qwen`, `doubao`, `comfyui` 路由; `src/services/pixai.ts` 獨立封裝 PixAI 客戶端; `package.json:23-41` 使用 React `19.3.1`, TypeScript `~7.0.2`, Vite `8.3.5`.
- 優勢: 不經由 MuAPI 等第三方聚合 gateway (與同類專案 [open-generative-ai](open-generative-ai.md) 最大差異), 支援 Google Gemini, OpenAI, 阿里百煉 Qwen, 火山方舟 Doubao, PixAI 與本機 ComfyUI 直連; 本機 Canvas 合成三合一拼圖與 IndexedDB 歷史保存讓瀏覽器端即可完成多圖參考生圖.
- 劣勢: 每個供應商的 payload 與參數格式都在 `aiGenerator.ts` (單檔約 `79.7 KB`) 硬編碼維護, 上游 API 改版時前端需同步更新.
- 結論: 直連模型且可呼叫本機 ComfyUI, 隱私與可控性明顯優於走第三方收費 gateway.

### ComfyUI 與 Agent Skills 可攜性

- 證據: `__init__.py:7-16` 匯出 `NODE_CLASS_MAPPINGS` 與 `WEB_DIRECTORY = "./comfyui_plugin/web"`; `comfyui_plugin/nodes.py:116,163,205,245` 實作 4 個節點並複用 ComfyUI 內建 `torch`/`Pillow`/`aiohttp`; `skills/pose-reference-all/SKILL.md:1-25` 定義檢索步驟與 `../../img/xxx.png` 相對路徑.
- 優勢: 放入 `ComfyUI/custom_nodes/` 免額外 `pip install` 即可用, 內建 `use_depth` 開關可直接接 ControlNet Depth; 9 個 `SKILL.md` 依領域切分 (`pose-reference-standard`, `costume-reference-anime` 等), 避免一次載入過多不相關分類.
- 劣勢: `SKILL.md` 規定圖片路徑相對於技能根目錄 (`../../img/`), 若只單獨安裝 `skills/` 到 `~/.agents/skills/` 而沒有保留整包 `img/`, Agent 會找不到圖檔 (`推論`: 需透過 symlink 指向完整 clone 目錄才能跨專案共用).
- 結論: ComfyUI 節點開箱即用價值最高; Agent Skills 需整包 clone 後以 symlink 掛載.

## 細節 (Details)

- **技術棧**: React `19.3.1` + TypeScript `~7.0.2` + Vite `8.3.5` (`Rolldown`) + Tailwind CSS `4.3.3` + TanStack Router/Query + `oxlint` (`package.json:6-41`).
- **介面語言**: 繁/簡中文為主 (`zh` 預設), 另含 `en` 與 `th` UI 及標籤層 (`data/i18n/`).
- **ComfyUI 安裝 (只讀/免額外相依)**:
  ```sh
  cd /path/to/ComfyUI/custom_nodes
  git clone --depth 1 https://github.com/anhao/ai-pose-gallery-zh.git
  ```
- **Web 本機試跑**:
  ```sh
  pnpm install && pnpm dev
  ```
- **本機現況**: 尚未安裝於本機 (僅於 `/tmp/ai-pose-gallery-zh-audit` 完成唯讀原始碼盤點後移除).

## 相關參考 (References)

- [open-generative-ai](open-generative-ai.md) — 同屬多模型生圖 Web Studio, 但依賴 MuAPI gateway 與 Electron 本機推論 (`sd.cpp`/`Wan2GP`), 無內建姿勢/服裝參考圖庫與 ComfyUI 節點
- [voicestudio](voicestudio.md) — 同目錄下的語音生成服務筆記
- [GitHub Repository: anhao/ai-pose-gallery-zh](https://github.com/anhao/ai-pose-gallery-zh)
- [Live Demo](https://ai-pose-gallery.anhao.app/)
