# modern-web-guidance

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/GoogleChrome/modern-web-guidance |
| Type | `skill` |
| Author / License | Google Chrome / Edge / Firefox / MDN (`GoogleChrome`) / `Apache-2.0` |
| Stats | 30,300 stars (`30.3k`), 1,300 forks (`1.3k`), `v1.0.4` (2026-12-12 via Google Search / GitHub) |
| Noted | 2026-12-12 |
| Brief | 由 Chrome、Edge、Firefox 與 MDN 共同維護的現代 Web 開發最佳實務指南, 經 Evals 精簡 Token 後讓 Coding Agent 優先使用原生平台 API |

## 摘要 (Summary)

`GoogleChrome/modern-web-guidance` (`30.3k` stars, Apache-2.0, `v1.0.4`) 針對「LLM 訓練資料常滯後、容易寫出過時 polyfill 或冗長第三方套件」的痛點, 彙整了涵蓋 **CSS & Layout (147 項功能)、HTML & DOM (38 項功能) 與 JavaScript & APIs (95 項功能)** 的現代瀏覽器原生最佳實務. 專案由 Chrome, Edge, Firefox 與 MDN 等瀏覽器標準方共同參與維護, 並透過評估 (evals) 刻意修剪掉「模型早就已經會的基礎常識」, 讓注入 Context 的指南高度精煉且省 Token. 適合`所有前端與全端網頁開發工作流` (`強烈建議採用`), 可有效防止 Agent 用笨重 JS 硬刻瀏覽器早已原生支援的表單驗證、切換開關 (`switch`)、IME 安全送出或自動填表等功能.

## 它是什麼 (What is it)

專為 AI Coding Agent 打造的精簡版現代 Web Platform 知識庫:
- **涵蓋規模**: 共計 `280` 項現代 Web 平台特性 (CSS/Layout `147` + HTML/DOM `38` + JS/APIs `95`).
- **核心設計原則**:
  1. **Performance & Accessibility**: 優先採用瀏覽器可原生優化且自帶無障礙語意的平台 API.
  2. **Responsible Fallbacks**: 引導模型使用輕量合理的降級方案, 而非動輒引入肥大 polyfill 或舊時代函式庫.
  3. **Token-Efficient by Evals**: 用評估測試主動刪去重複常識, 只留模型容易寫錯或不知道的新特性 (例如 `ime-safe-enter-submit`、`animated-select-picker`、原生 HTML `switch`、互動後才顯示錯誤的 `validate-input-after-interaction`).

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 技術權威與跨瀏覽器正確性 | Chrome, Edge, Firefox 與 MDN 共同參與維護, 降級策略可靠 | 對需支援極老舊瀏覽器 (如已淘汰舊版環境) 的企業內網可能過於前衛 (`推論`) | 現代 Web 開發的最高權威標準 |
| Token 經濟性與實戰價值 | 經 Evals 修剪廢話, 專攻「IME 輸入法誤送」「過早顯示驗證紅字」等痛點 | 需要 `Node.js 22+` 執行安裝精靈 | 低 Token 成本換取極高前端品質 |
| 程式碼安全與依賴 | Apache-2.0 開源, 純指引內容不引入執行期套件依賴 | `未 clone 原始碼逐行檢視` `modern-web-guidance-src` 全部分類細則 | 零執行期風險, 隨時可裝 |

### 技術權威與跨瀏覽器正確性

- 證據: GitHub README (2026-12-12) 列出 `147` 項 CSS/Layout、`38` 項 HTML/DOM 與 `95` 項 JS/APIs 特性, 並明確強調「Performance & Accessibility」與「Responsible Fallbacks」.
- 優勢: 不會偏頗單一瀏覽器私有特性, 而是提供負責任的跨瀏覽器漸進增強寫法.
- 劣勢: 若專案高度綁定特定舊版 UI 框架的封裝元件 (不允許使用原生 HTML 表單控制項), 部分規則需手動取捨 (`推論`).
- 結論: 讓 Agent 寫出更少 bug、更少外部依賴的乾淨前端碼.

### Token 經濟性與實戰價值

- 證據: README 指出「The guides are designed to be token-efficient; we run evals enabling us to prune lowest-common-denominator content that models already know」, 例如獨立條目 `ime-safe-enter-submit` 專門防止中文/日文輸入法組字時按 Enter 誤觸送出.
- 優勢: 針對亞洲語系開發者極常踩到的 IME Enter 送出 Bug 與表單體驗細節都直接給出標準解法.
- 劣勢: 依賴模型主動觸發或讀取對應主題文件 (`推論`).
- 結論: 特別建議中文開發者與現代 Web 團隊納入常駐開發 Skills.

## 細節 (Details)

- **互動式安裝精靈 (需 `Node.js 22+`)**:
  ```sh
  npx modern-web-guidance@latest install
  ```
- **代表性指引主題 (以 `forms` 為例)**: `animated-select-picker`, `autofill-*-form`, `brand-consistent-forms`, `form-fields-automatically-fit-contents`, `ime-safe-enter-submit`, `slider`, `sms-otp-form`, `switch`, `validate-input-after-interaction`.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [agent-skills](agent-skills.md) — Addy Osmani 維護的完整 SDLC 開發工作流 (含 Web 效能與無障礙檢查)
- [impeccable](../anti-slop/design/impeccable.md) — 反 AI slop 網頁設計規範
- [GitHub Repository: GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance)
