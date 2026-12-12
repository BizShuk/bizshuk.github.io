# ECC (Everything Claude Code)

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/affaan-m/ECC |
| Type | `skill` |
| Author / License | Affaan Mustafa (`@affaan`) / `MIT` (`LICENSE:1-21`, npm package `ecc-universal`) |
| Stats | 321,566 stars, 47,060 forks, 312 open issues, last push `2026-12-10`, version `2.2.3` (2026-12-12 via GitHub API & `VERSION:1`) |
| Noted | 2026-12-12 |
| Brief | 跨 Agent Harness 效能最佳化與治理系統: 提供模組化 skills, hooks, instincts 學習與安全邊界 |

## 摘要 (Summary)

`affaan-m/ECC` (`ecc-universal` v2.2.3) 是針對 Claude Code, Codex, OpenCode, Cursor, Gemini, Hermes 等多款 coding agent 設計的模組化 harness 系統, 收錄 `328` 個 skills, `72` 個 agents, `99` 個 commands, `22` 類語言/領域 rules, 分級 hooks 管線以及實驗性 Rust 控制面 (`ecc2/`). 最大優勢是透過 `manifests/` 支援按 profile/module 精準安裝與 `standard`/`strict` hook 旗標切換, 且安全性考量完整 (`install.sh --ignore-scripts`, GateGuard, config-protection); 最大限制是整包體積龐大 (~`65 MB` git object size) 且 `hooks.json` 的跨平台路徑解析邏輯極複雜, 全量裝入易造成 context 膨脹. 適合`選擇性挑取其安全 hooks, continuous-learning 概念或特定領域 skills` (`觀望` / `選擇性採用`; 不建議全量盲裝).

## 它是什麼 (What is it)

為了解決多款 AI coding agent 之間規範零散, 長 session 記憶流失, 危險指令缺乏防護與 token 浪費等問題, 將 agent 工作流拆成可組裝的 5 層元件:

| 元件層 | 目錄 / 規模 | 核心機制 |
| --- | --- | --- |
| Skills & Commands | `skills/` (`328` 目錄), `commands/` (`99` 檔) | 涵蓋 TDD, code review, security, 各語言最佳實務與簡報/媒體工作流 |
| Agents & Rules | `agents/` (`72` 檔), `rules/` (`22` 目錄) | 角色專責子代理與語言/通用規範 (`common`, `golang`, `typescript`, `python` 等) |
| Hooks 治理管線 | `hooks/hooks.json`, `hooks/hooks.metadata.json` | 以 `run-with-flags.js` 控制 `standard` / `strict` 兩級檢查, 含 GateGuard 與防改 linter config |
| 安裝與 Profile | `install.sh`, `manifests/install-*.json` | 支援依 profile/module 挑選安裝, 避免一次灌入全部 328 個 skills |
| 跨工具適配 & ECC2 | `.claude-plugin/`, `.codex-plugin/`, `.hermes/`, `ecc2/` | 對應各 CLI 的設定目錄, 並於 `ecc2/` 以 Rust 實作獨立 harness 控制面 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 安全邊界 (權限與防護) | `--ignore-scripts` 安裝, GateGuard 與鎖定 linter config | `hooks.json` 內嵌大段 `node -e` 動態路徑搜尋腳本 | 防護設計紮實, 適合參考 |
| 跨 Agent 可攜性 | 同時支援 10+ CLI/IDE 目錄與模組化 manifests | 深度依賴 Node.js hooks 執行環境, 非原生純 Markdown | 跨 CLI 需配合對應適配層 |
| 觸發與 Context 負擔 | `manifests/install-profiles.json` 可分組安裝 | `328` skills + `99` commands 全裝極易稀釋 context | 務必只裝需要的 module |
| 維護活躍度與生態 | 321k stars, 2026-12 持續更新至 v2.2.3 | 體積大且同時維護 JS/Python/Rust 三套工具鏈 | 活躍度極高但結構較重 |

### 安全邊界 (權限與防護)

- 證據: `install.sh:28-31` 使用 `npm install --ignore-scripts` 阻斷相依套件 RCE; `hooks/hooks.metadata.json:6-44` 定義 `pre:bash:dispatcher` (GateGuard), `pre:config-protection` (阻擋修改 linter/formatter 設定迫使 agent 修程式本身), `pre:governance-capture` 與 `pre:mcp-health-check`.
- 優勢: 把「禁止 agent 靠放寬 lint 規則繞過錯誤」做成 `PreToolUse` hook, 加上 Bash/PowerShell preflight 與 MCP 健康檢查, 比純靠 prompt 寫規則可靠得多.
- 劣勢: `hooks/hooks.json:9,18,28,38` 每條 hook 都內嵌長段 `node -e` 動態解析 `CLAUDE_PLUGIN_ROOT`, WSL 磁碟路徑與 plugins cache, 除錯門檻較高.
- 結論: `pre:config-protection` 與 `GateGuard` 設計極具參考價值, 可單獨抽進個人環境.

### 跨 Agent 可攜性

- 證據: `package.json:2,53-74` 發布為 `ecc-universal`, 打包 `.agents/`, `.claude-plugin/`, `.codex-plugin/`, `.cursor/`, `.gemini/`, `.hermes/`, `.opencode/`, `.kiro/`, `.trae/`, `.zed/` 等目錄; `hooks/` 另提供 `codex-hooks.json`, `antigravity-hooks.json`, `qoder-hooks.json` 與 `hermes/`.
- 優勢: 不再只綁死 Claude Code, 針對各家 CLI 的 hook 格式與 plugin manifest 分開打包, 並用 `install.sh` + `scripts/install-apply.js` 統一分發.
- 劣勢: 核心執行層高度依賴 Node.js (`scripts/hooks/`) 與本機環境變數; 不支援 Node runtime 或無 hook 機制的純雲端對話環境無法直接使用自動化防護.
- 結論: 適合多 CLI 並用者, 但不同 CLI 的能力上限仍受限於該 CLI 是否開放 hook API.

### 觸發與 Context 負擔

- 證據: Repo 內計數為 `328` 個 skills 目錄, `72` 個 agents, `99` 個 commands (`VERSION: 2.2.3`); `manifests/` 拆出 `install-profiles.json`, `install-modules.json`, `install-components.json` 與 `context-packs/` 控管載入範圍.
- 優勢: 作者顯然已意識到過度膨脹問題, 因此提供 `manifests/` 分組安裝與 `pre:edit-write:suggest-compact` (`hooks.metadata.json:21-24`) 在邏輯節點提醒手動壓縮 context.
- 劣勢: 若未透過 profile 過濾而全量掛載, 數百個 skill descriptions 與 rules 會直接佔用大量 system/context tokens, 反而提高誤觸發率 (`推論`: 實務上僅挑 5–10 個高頻 skill 效果最佳).
- 結論: 當成「元件軍火庫」挑選特定 module 安裝, 切忌整包全載.

### 維護活躍度與生態

- 證據: GitHub API 顯示 `321,566` stars, `47,060` forks, `pushed_at: 2026-12-10` (2026-12-12); 根目錄同時包含 `package.json` (JS/TS), `pyproject.toml` + `ecc_dashboard.py` (Python) 與 `ecc2/Cargo.toml` (Rust).
- 優勢: 社群規模極大, 從 shortform/longform/security guide 到實際可跑的 hooks 與 CI 腳本迭代迅速.
- 劣勢: 同時涵蓋 JS, Python 與實驗性 Rust (`ecc2/`), 專案複雜度與檔案數快速膨脹, 升級時需留意 breaking change 與 config 相容性.
- 結論: 值得長期追蹤其設計模式 (特別是 continuous learning instincts 與 governance hooks).

## 細節 (Details)

- **安裝方式 (僅列出, 尚未安裝於本機)**:
  ```sh
  npx ecc-universal --help
  # 或 clone 後用 install.sh 指定 profile/module 安裝
  git clone --depth 1 https://github.com/affaan-m/ECC.git
  ./ECC/install.sh --help
  ```
- **核心文件導讀**: `the-shortform-guide.md`, `the-longform-guide.md`, `the-security-guide.md`, `COMMANDS-QUICK-REF.md`.
- **本機現況**: 僅於 `/tmp/ecc-audit` 完成唯讀原始碼盤點後移除, 尚未安裝.

## 相關參考 (References)

- [superpowers](superpowers.md) — 同屬跨 CLI 開發工作流 skill 集, 但聚焦單線程 TDD/計畫紀律 (規模精簡許多, 無龐大 hook/rust 控制面)
- [Claude Code Hooks Workflow（The AI Maker — Wyndo）](../claude-code/Claude%20Code%20Hooks%20Workflow%EF%BC%88The%20AI%20Maker%20%E2%80%94%20Wyndo%EF%BC%89.md) — Hooks 自動化工作流實戰對照
- [GitHub Repository: affaan-m/ECC](https://github.com/affaan-m/ECC)
