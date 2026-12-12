# astryx

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/meta/astryx |
| Type | `skill` |
| Author / License | Meta Platforms, Inc. (`meta`) / `MIT` |
| Stats | 36,000 stars (`36k`), 2,800 forks (`2.8k`), Beta (2026-12-12 via Google Search / GitHub) |
| Noted | 2026-12-12 |
| Brief | Meta 推出的開源 Agent-Ready 設計系統 (React 19+ / StyleX), 透過統一 CLI 與可 `swizzle` 的元件讓人類與 AI 用同一套規範協作 |

## 摘要 (Summary)

`meta/astryx` (`36k` stars, MIT, Beta) 是 Meta 專為「人類與 AI Coding Agent 共同開發」設計的開源 UI 元件系統, 底層以 React 19+ 與 StyleX 建構, 但對消費者完全隱藏樣式實作細節——使用者只需匯入預建 CSS 即可使用強型別元件, 無需額外設定 Babel 或 PostCSS 外掛, 也能直接用 Tailwind、CSS Modules 或純 CSS 的 `className` 覆寫樣式. 它同時提供 `@astryxdesign/cli` (`Node.js 22.13+`)、`7` 套現成 CSS 變數主題 (`neutral`, `butter`, `chocolate`, `matcha`, `stone`, `gothic`, `y2k`) 以及 `swizzle` 指令直接將元件完整原始碼彈出至專案內接管. 目前處於 **Beta** 階段, 圖表套件 (`@astryxdesign/vega`, `@astryxdesign/charts`) 僅於 `@canary` 標籤釋出, 尚未穩定.

## 它是什麼 (What is it)

為人類與 AI 雙向優化的現代 React 設計系統:
- **零建置鎖定 (No styling lock-in)**: 內部用 StyleX 編譯預建 CSS, 外部可用任意 CSS 方案透過 `className` 客製, 主題則是純 CSS Custom Properties 覆寫.
- **開放內部與 `swizzle`**: 開放底層組合積木, 需要深度魔改時可執行 `swizzle` 把元件原始碼匯出至本地專案自行擁有.
- **人機合一 CLI (`@astryxdesign/cli`)**: API 命名規則、文件與 CLI 查詢介面 (`astryx component --list`, `astryx docs`) 同步設計, 讓開發者與 Agent 依循完全相同的參考來源寫出可預測的程式碼.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| AI 協作與可預測性 | 統一的命名/Prop 規範 + CLI 即時查文件, 降低 Agent 幻覺 | 目前仍為 Beta 階段, API 未來仍可能有變動風險 (`推論`) | 專為 Agent 時代設計的新世代元件庫 |
| 樣式彈性與整合成本 | 免 Babel/PostCSS 外掛, 支援 Tailwind 覆寫與 7 套即用主題 | 強制依賴 React 19+ 與較新的 Node.js (`22.13.0+`) | 適合全新 React 19+ 專案, 舊版升級成本較高 |
| 元件完整度與成熟度 | 支援 `swizzle` 接管原始碼; MIT 授權極寬鬆 | `@astryxdesign/vega` 與 `charts` 僅發佈 `@canary`, `@astryxdesign/lab` 未發佈至 npm | 核心 UI 元件可用, 圖表與實驗元件尚待穩定 |

### AI 協作與可預測性

- 證據: GitHub README (2026-12-12) 強調「One system for humans and AI」原則, 並建議於 `package.json` 註冊 `"astryx": "node node_modules/@astryxdesign/cli/clients/cli/bin/astryx.mjs"`, 避免 AI 助理直接呼叫全域路徑時出錯.
- 優勢: 把「讓 AI 看懂文件與元件結構」直接內建在 CLI 與一致性規則裡, 減少模型亂猜 Prop 名稱的機率.
- 劣勢: `未 clone 原始碼逐行檢視` 內建文件與元件覆蓋數量.
- 結論: 若團隊正要啟動 React 19+ 新專案且大量依賴 Coding Agent, 非常值得列入候選.

### 樣式彈性與整合成本

- 證據: README 說明預建 CSS + Theme Provider 即可運作, 7 套主題 (`neutral`, `butter`, `chocolate`, `matcha`, `stone`, `gothic`, `y2k`) 皆透過 CSS 變數覆寫達成.
- 優勢: 不需把整套專案綁死在 StyleX 編譯器上, 也能享有 StyleX 的編譯效能與原子化產出.
- 劣勢: 對尚停留在 React 18 或舊版 Node.js 的既有專案無法直接無痛導入 (`推論`).
- 結論: 技術債低且設計理念先進, 唯須留意 Beta 狀態與 React 19+ 前置條件.

## 細節 (Details)

- **初始化與全域 CLI**:
  ```sh
  npx @astryxdesign/cli init
  # 或全域安裝讓每個資料夾與 Agent 都能取用
  npm i -g @astryxdesign/cli
  ```
- **環境需求**: React 19+、消費者專案 CLI 需 Node.js `22.13.0+` (本地開發 Repo 需 `.nvmrc` 指定版本與 `pnpm 11`).
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [hallmark](../anti-slop/design/hallmark.md) / [impeccable](../anti-slop/design/impeccable.md) — 搭配確保 AI 生成前端不流於俗套的設計規範
- [GitHub Repository: meta/astryx](https://github.com/meta/astryx)
