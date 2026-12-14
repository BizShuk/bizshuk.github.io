# 技術筆記與外部參考索引 (Tech Notes & External References)

收錄與評估跨 AI Agent 生態系的外部工具, 技能 (Skills), 記憶系統 (Memory), 桌面應用 (Apps), 服務參考與技術文章摘要, 依類別分置於各子目錄.

## 精選工具 (Featured Tools)

| 工具 / 專案 | 類別 | 定位與核心能力 | 詳細筆記 |
| :--- | :--- | :--- | :--- |
| **agent-desktop-macos** | `skill` | **macOS 桌面自動化 (Desktop Automation)**：透過原生 Accessibility Tree 觀察與操作桌面 App，支援 Menu Bar / Dock / 通知中心、Native Address Refs (`@ref`)、Headed/Headless 分流與 Chromium/Electron CDP 控制，並提供 TCC 權限引導與故障排除。 | [`skill/agent-desktop-macos.md`](skill/agent-desktop-macos.md) |
| **MarkItDown** | `tool` | **文件轉 Markdown (Document-to-Markdown)**：Microsoft 維護的 Python CLI / Library / MCP Server，將 PDF、Office（Word / PowerPoint / Excel）、EPUB、`.msg`、音訊與 YouTube 字幕轉為保留結構的 Markdown，作為 Agent 讀檔與 RAG 前處理管線（可選 `markitdown-ocr` 或 Azure 後端）。 | [`tool/markitdown.md`](tool/markitdown.md) |
| **Claude-Mem** | `memory` | **跨 Session 自動記憶 (Automatic Session Memory)**：以 Hooks + 本機 Worker + Observer Agent 自動記錄 Tool Call 為 Observation（SQLite FTS5 + Chroma），於下次 Session 開場注入精簡 Index，並透過 `search` → `timeline` → `get_observations` 漸進展開細節以節省 Token。 | [`memory/session/claude-mem.md`](memory/session/claude-mem.md) |
| **OpenWhispr** | `app` | **Privacy-First 語音轉文字與會議筆記 (Voice-to-Text & Meeting Notes)**：開源免費桌面 App，支援全域 Hotkey 語音聽寫、翻譯、Voice Assistant 與會議講者辨識 (Speaker Diarization)；支援本機離線 ASR (`whisper.cpp` / `sherpa-onnx`) 或 BYOK，並提供 Public API 與 MCP Server 整合。 | [`app/openwhispr.md`](app/openwhispr.md) |

## 目錄結構 (Directory Structure)

| 目錄 | 說明 |
| :--- | :--- |
| `agent/` | AI Agent 真實應用案例庫與實踐模式參考 (`agentusecases`) |
| `app/` | 桌面與終端整合應用參考 (`openwhispr`, `orca`) |
| `anti-slop/` | 反 AI slop 的 skill 與工具, 依產出類型分子目錄; `anti-slop/README.md` 依輸入來源 (`AI output` / `Human output`) 對照每個工具 |
| `anti-slop/coding/` | 擋下低證據程式碼寫法的 lint 規則 (`anti-slop` by dmmulroy) |
| `anti-slop/design/` | 反 AI slop 的 UI / 網頁設計 skill (`hallmark`, `impeccable`, `taste-skill`, `unslop` by heydamir) |
| `anti-slop/writing/` | 去除 AI 寫作痕跡的 prose skill 與工具 (`humanizer`, `humanizer-skill`, `no-ai-slop`, `slopkit`, `soundshuman`, `stop-slop`, `skill-deslop`, `anti-ai-slop-writing`, `anti-slop` by elithrar, `unslop` by mshumer, `text-anti-slop-writing-assistant`) |
| `claude-code/` | Claude Code 工作流與瀏覽器除錯整合筆記 (`Claude Code Hooks Workflow`, `Chrome DevTools MCP`) |
| `llm/` | LLM 評估方法論與極簡實作筆記 (`How to Evaluate LLM Summarization`, `microgpt.py`) |
| `memory/` | 跨 Session 記憶, 知識圖譜與脈絡檢索工具 (`codegraph`, `gbrain`, `GBrain Self-Wiring Memory Layer Tutorial (MarkTechPost)`) |
| `memory/session/` | 自動捕捉 agent session 的經驗記憶 (`claude-mem`, `agentmemory`, `mempalace`, `memsearch`) |
| `model/` | 外部模型實測與能力評估 (`Kronos`, `ocria-nano-1`) |
| `service/` | 可自架 (Self-hosted) 或雲端協作與生成式服務 (`tick-stock-panel`) |
| `service/generative-media/` | 圖片, 影片與語音生成服務 (`open-generative-ai`, `voicestudio`) |
| `service/gsc/` | 自架多帳號 Google Search Console 中控台與 SEO MCP 服務 (`gsc-hub`, `OpenGSC`, `SEOConsole`) |
| `service/workspace/` | 筆記, 知識庫與專案管理平台 (`appflowy`, `openproject`) |
| `skill/` | 外部 Agent Skills 評估與安裝指引 (`agent-desktop-macos`, `last30days-skill`, `superpowers`, `web-design-guidelines`) |
| `skill/animation/` | 附 skill 的動畫與特效 library (`pixelfx`, `line-art-animation`, `svg-scene-atlas`) |
| `skill/diagram/` | 架構圖與視覺繪圖 skill (`architecture-diagram`, `diagram-design`, `excalidraw`, `archify`) |
| `skill/google-workspace/` | Gmail 與 Google Workspace 操作 skill (`gmail`, `gmail-workflows`, `gws`) |
| `skill/security/` | 程式碼安全稽核與外部漏洞賞金 skill (`security-audit-skill`, `Claude-BugHunter`) |
| `skill/seo/` | 搜尋引擎最佳化 (SEO) 與生成式引擎最佳化 (GEO) skill (`claude-seo`, `seo-skills`) |
| `tool/` | 命令列與開發輔助工具 (`colab-llm-playground`, `llmfit`, `markitdown`, `mobile-agent-testers`) |
| `usage/` | Token 用量與花費追蹤工具 (`ccusage`, `claude-spend`, `tokscale`) |
| `video/` | 影片理解, 剪輯與自動化後製工具及 Agent Skills (`autoclip`, `openshot-qt`, `video-use`) |
| `web/water/` | WebGL / WebGPU 即時水面與海洋渲染實作及比較 |
