# Chrome DevTools MCP：讓 Claude Code 直接控制已登入的 Chrome 瀏覽器（作者：Jerry Wang @jerry_wang_1109）

## Brief and link

- **完整連結**：https://www.threads.com/@jerry_wang_1109/post/DVyDTZoE0pv?xmt=AQF0146FB2fuTha9Kij8Jkf_tXcejk2zNHWzt4YDl7tDNAkhKLJThX7veyaXo4yJQ84DqKs5&slof=1
- **內容簡介**：由於 Threads 平台設有動態載入與登入防爬限制，無法直接抓取原始網頁 DOM；以下結合公開 Threads 開發者筆記彙整（`ai-vibe-coding-notes-form-threads`）與 Chrome 官方技術文件還原該篇貼文核心內容。Jerry Wang（`@jerry_wang_1109`）在文中分享了 Chrome 146 搭配 Chrome DevTools MCP 的實戰技巧——透過開啟瀏覽器內建的遠端偵錯（Remote Debugging），讓 Claude Code 等 AI Agent 如同「長了眼睛」般直接接管使用者現有的 Chrome 視窗，無需額外啟動無頭瀏覽器（Headless Browser）或重新登入帳號，即可進行自動化操作與除錯。

## Keypoints

- **核心概念（為 AI 裝上眼睛與雙手）**：傳統 Playwright / Puppeteer 自動化通常會開啟一個全新的乾淨瀏覽器 Profile，每次都需重新處理登入驗證與 Cookie；透過 Chrome 146 整合 Chrome DevTools MCP（Model Context Protocol），AI 可以直接連線到使用者正在執行的 Chrome 執行個體（Active Session），即時讀取畫面、點擊元素並分析網路封包。
- **啟用方式（Chrome 146 遠端偵錯設定）**：
  1. 將 Google Chrome 升級至 Chrome 146（或以上版本）。
  2. 在網址列輸入 `chrome://inspect/#remote-debugging`（或 `chrome://inspect/remote-debugging`），開啟 **Allow remote debugging（允許遠端偵錯）** 開關。
  3. 在 Claude Code 或 MCP 設定檔中掛載 `chrome-devtools-mcp`（搭配 `--autoConnect` 參數），連線時瀏覽器會彈出權限確認視窗，點擊允許即可接管。
- **三大實戰應用場景**：
  - **社群與網站自動發文**：直接沿用瀏覽器內已登入的 Session 狀態，自動填寫表單並發布內容。
  - **抓取後台數據**：針對需要登入權限的 SaaS 後台或數據儀表板，直接讀取渲染後的 DOM 資料並彙整分析。
  - **尋找隱藏 API 與除錯**：透過 Chrome DevTools Protocol（CDP）即時監控 Network 面板請求與 Console 錯誤訊息，快速定位前端請求結構與隱藏 API 端點。

## References

- [原始貼文（Threads）— Jerry Wang (@jerry_wang_1109) on Threads](https://www.threads.com/@jerry_wang_1109/post/DVyDTZoE0pv)
- [社群收錄來源 — Claude Code & Vibe Coding 實戰 Tips（GitHub 社群整理）](https://github.com/nadinelipeiyu-jpg/ai-vibe-coding-notes-form-threads)
- [官方開源專案 — ChromeDevTools / chrome-devtools-mcp (GitHub)](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [官方技術部落格 — Let your Coding Agent debug your browser session with Chrome DevTools MCP (Chrome for Developers)](https://developer.chrome.com/blog/chrome-devtools-mcp-debug-your-browser-session)
