# plannotator

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/backnotprop/plannotator |
| Type | `tool` |
| Author / License | `backnotprop` / Dual `Apache-2.0` or `MIT` |
| Stats | 17,200 stars (`17.2k`), 1,400 forks (`1.4k`), 44 watching, 16,870 commits (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 為 AI Coding Agent 提供本機瀏覽器互動審查介面, 用於視覺化批註實作計畫 (`ExitPlanMode`), Git Diff/PR 與網頁預覽 |

## 摘要 (Summary)

`backnotprop/plannotator` (`17.2k` stars, Dual Apache-2.0/MIT, `https://plannotator.ai/`) 解決「終端機裡閱讀長篇 AI 計畫與 Diff 很痛苦」的問題: 它掛載在 Agent 的 `ExitPlanMode` Hook 或 Slash Command 上, 在本機瀏覽器打開乾淨的互動 UI, 讓開發者像在 Google Docs / GitHub PR 一樣逐段劃線批註計畫 (`/plannotator-review`)、審查程式碼變更 (支援 Git, GitButler, `jj`, `p4`, GitHub/GitLab 與 Guided Review 章節導覽) 或標註 HTML/線上網頁 (`/plannotator-annotate`), 並把結構化修改意見回傳給 Agent. 亦支援 `Plannotator Inbox` 非同步多 Agent 審查與 `Herdr Annotate` / `plannotator-tui`, 整合覆蓋 Claude Code, Codex, Gemini CLI, OpenCode, Cursor/VS Code, Obsidian, Bear, Notion. 安全方面具 SHA256 + SLSA provenance + CycloneDX SBOM + Grype 掃描, 唯獨**遠端 SSH 模式預設綁定 `0.0.0.0:19432` 且無登入驗證**, 使用時務必保持在 SSH Tunnel 內.

## 它是什麼 (What is it)

專注於 **Human-in-the-loop 審查體驗** 的本機協作層, 四大核心模式:
- **Plan Review (`ExitPlanMode` Hook)**: 攔截 Agent 送出的執行計畫, 讓使用者在瀏覽器中標註核准或退回修改.
- **Code / PR Review (`/plannotator-review`)**: 支援 Git, GitButler, Jujutsu (`jj`), Perforce (`p4`) 及 GitHub/GitLab PR, 並提供 Guided Review 章節式導覽.
- **Web / HTML Annotation (`/plannotator-annotate`)**: 直接對本機 HTML 或即時網址進行視覺化標註回饋.
- **Plannotator Inbox & TUI**: 支援多 Agent 非同步審查佇列 (`plannotator inbox mcp`) 與終端機介面 (`plannotator-tui`).

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 審查體驗與生態整合 | 支援 10+ 種 Agent 與多種 VCS (`jj`, `p4`, GitButler), 並可匯出至 Obsidian/Notion | 需要在終端機與瀏覽器之間切換焦點 (`推論`) | 大型重構或寫長規格時大幅減輕眼壓 |
| 供應鏈安全與資料隱私 | 提供 SHA256, SLSA provenance, CycloneDX SBOM 與 Grype 門檻; 可用 `PLANNOTATOR_SHARE=disabled` 禁分享 | 遠端 SSH 模式綁定 `0.0.0.0:19432` 且**無登入驗證**; 預設分享會加密上傳保留 7 天 | 本機使用極安心; 遠端使用必須靠 SSH Tunnel 保護 |
| 成熟度與更新節奏 | `16,870` commits 與雙重寬鬆授權 (`Apache-2.0` / `MIT`) | `未 clone 原始碼逐行檢視` Hook 腳本與本機 Server 細節 | 工程品質與透明度高 |

### 審查體驗與生態整合

- 證據: GitHub README (2026-12-12) 列出整合對象涵蓋 Claude Code, Codex, Copilot CLI, Gemini CLI, OpenCode, Kiro, Droid, Amp, Pi, DeepSeek Harness, T3, ZCode, VS Code, Obsidian, Bear, Notion, 以及 Git/GitButler/`jj`/`p4` 與 GitHub/GitLab.
- 優勢: 不論團隊用哪套 VCS 或哪家 AI CLI, 都能用一致的視覺介面做 Plan 與 Diff Review.
- 劣勢: 純粹極簡派開發者可能偏好直接在終端機快速按下 Enter 放行 (`推論`).
- 結論: 特別適合複雜任務的 Plan Mode 與多檔案 Diff 審核.

### 供應鏈安全與資料隱私

- 證據: README 明確記載 release 附帶 SHA256, SLSA provenance, CycloneDX SBOM 與 Grype 掃描; 分享功能透過連結或 7 天加密上傳 (可用 `PLANNOTATOR_SHARE=disabled` 關閉); 遠端 SSH 模式綁定 `0.0.0.0:19432` 且無登入機制.
- 優勢: 供應鏈安全規範比一般獨立開發者工具嚴謹許多, 且提供顯式停用雲端分享的環境變數.
- 劣勢: 若使用者在雲端主機誤開遠端模式且防火牆開放 `19432` port, 將導致審查內容裸奔 (`推論`).
- 結論: 企業或隱私敏感專案務必設定 `PLANNOTATOR_SHARE=disabled` 並嚴禁直接對外曝露 `19432` port.

## 細節 (Details)

- **官方網站**: https://plannotator.ai/
- **隱私建議設定**:
  ```sh
  export PLANNOTATOR_SHARE=disabled
  ```
- **安全提醒**: 遠端開發請透過 `ssh -L 19432:localhost:19432 ...` 轉發, 切勿將 `19432` port 暴露於公開網路.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [GitHub Repository: backnotprop/plannotator](https://github.com/backnotprop/plannotator)
