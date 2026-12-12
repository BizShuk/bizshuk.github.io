# Orca

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/stablyai/orca |
| Type | `project` (desktop app + CLI + mobile app) |
| Author / License | `stablyai` (repo topic 標示 `yc-backed`) / `MIT` |
| Stats | `162,597` stars, `10,450` forks, `6,817` open issues (不含 PR), last push `2026-12-07`, latest release `v1.4.295` (`2026-12-07`) (`2026-12-07` via GitHub API) |
| Noted | `2026-12-07` |
| Brief | 給同時使用多個 coding agent CLI 的開發者, 用自己的訂閱在一個 agent IDE 裡平行執行, 監看, review 與遠端操控 |

## 摘要 (Summary)

`Orca` 是 Electron 桌面 app, 把 Claude Code, Codex, Grok, Antigravity 等既有 agent CLI 放進同一個工作區, 加上 git worktree 隔離, diff review, 內建瀏覽器, 手機遙控與 `orca` CLI; agent 用你自己的登入執行, Orca 不賣模型額度.
最大優勢是跨 agent 整合深度與遠端能力: 多家 agent 的狀態集中顯示, agent 也能用 `orca` CLI 指派工作給其他 agent.
最大限制是預設值偏寬鬆: 新安裝的 agent 權限預設為 `full-access` (Claude 即 `--dangerously-skip-permissions`), telemetry 預設開啟, 並會自動把 hooks 寫進各 agent 的全域設定.
適合同時跑多個 agent, 以 branch / PR 交付, 或需要從手機接手的人; 若一次只跑 1-2 個 terminal session 且直接在 master 工作, 核心的 worktree 流程用不太到.
建議 `觀望`: 現行規則是在 master 工作且不開 worktree, 本機只有 16 GB RAM, 而多 agent 記憶體問題仍有 open issue; 要試用先關 Yolo mode 與 telemetry.

## 它是什麼 (What is it)

解決的問題: 同時開多個 agent 時, terminal 分散, 檔案互相覆寫, 不知道哪個 agent 在等回覆. Orca 不取代 agent, 而是包在外層的執行與監看介面.

| 元件 | 職責 | 依據 |
| --- | --- | --- |
| Desktop app | Electron `45.6.1` + React 19; terminal, Chat UI, editor, diff, 內建瀏覽器的 split panes | `package.json:335,376`, `README.md` |
| Worktree | 每個任務一份 `git worktree`, 各有 branch 與 terminal | [worktrees 文件](https://orca.dev/docs/model/worktrees) |
| Agent hooks | agent 事件 POST 到本機 loopback server, 顯示 working / blocked / done; 沒有 hook 時以 `OSC 7501` 補位 | `src/main/agent-hooks/README.md:3-21` |
| `orca` CLI + skills | agent 可建立 worktree, 啟動其他 agent, 傳訊息, 操作瀏覽器 | `skill-guides/orca-cli.md`, `skill-guides/orchestration.md` |
| Remote | SSH host, Remote Orca Server (`orca serve`), per-workspace VM (experimental) | [ways-to-run 文件](https://orca.dev/docs/ways-to-run) |
| Mobile + Relay | 手機經 LAN / Tailscale 直連, 或經 Orca Relay 轉送 | [mobile 文件](https://orca.dev/docs/mobile), `cloud/README.md` |
| Bots | 從 Slack / Linear / GitHub 指派工作, 在你的電腦上執行 | [bots security 文件](https://orca.dev/docs/bots/security) |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 權限預設與安全邊界 | onboarding 有明確的 Yolo mode 開關, 可逐 agent 覆寫 | 預設 `full-access`; bot 沿用同一預設 | 試用前先改權限 |
| 隱私與資料流 | 本機模式不需 relay, telemetry 排除 prompt 與程式碼, 遠端協定有 E2EE | 新安裝 telemetry 預設開啟; bot 的文字會暫存 Orca Cloud | 本機用可接受, bots 要另外評估 |
| 既有 agent 設定的整合 | 支援 Claude, Codex, Antigravity, Grok, Hermes 等; 保留使用者自訂 statusLine | 自動改寫全域 hooks, Claude 設定會膨脹約 46 KB | 整合深, 侵入性也高 |
| Worktree 工作流契合度 | 平行任務互不覆寫, 也能指定現有工作區 | 主流程以 branch / PR 為中心 | 與 master-only 習慣不合 |
| 資源用量與版本穩定度 | 幾乎每日發版, maintainer 有回應並持續修記憶體 | 多 agent 記憶體飽和與 idle GPU 用量 issue 仍 open | 16 GB 機器需先實測 |

### 權限預設與安全邊界

- 證據:
  - `src/shared/settings/default-global-settings.ts:283`: `agentPermissionDefault: 'full-access'`; 同檔 `:177` 的 Chat UI 預設也是 `full-access`.
  - `src/shared/agent-launch/permissions/tui-agent-permissions.ts:16-50`: full access 對應的旗標, Claude 與 Antigravity 為 `--dangerously-skip-permissions`, Codex 為 `--dangerously-bypass-approvals-and-sandbox`, Grok 為 `--permission-mode bypassPermissions`.
  - `src/renderer/src/components/onboarding/YoloPermissionsControl.tsx:47-63` 與 `AgentStep.tsx:59`: onboarding 顯示 `Yolo mode` 開關與警語, 元件預設值為 `true`.
  - [bots security 文件](https://orca.dev/docs/bots/security): 新 bot 沿用 chat 預設的 Full access, 頁面沒有描述 sandbox, 並寫明 `None of these settings is a guarantee`.
- 優勢: 開關在初次設定就看得到, 也能改成 agent 自己的設定; Claude, Codex, Cursor, Antigravity 另有 `auto` 模式 (`tui-agent-permissions.ts:6-14`).
- 劣勢: 一路按下一步就會讓 agent 不經詢問執行指令. Worktree 只隔離 git 檔案, 不隔離 home 目錄, 憑證或網路 (`推論`, 依 `git worktree` 機制).
- 結論: 先關閉 Yolo mode 再加入任何 repo; 要開放他人使用的 bot 應改為 Ask for approval.

### 隱私與資料流

- 證據:
  - `src/main/persistence/loading-store/profile-loading/loaded-cohort-migrations.ts:310-316`: 全新安裝的 telemetry `optedIn` 設為 `true`; 送往 `https://us.i.posthog.com` (`src/main/telemetry/posthog-transport.ts:94`).
  - `src/main/telemetry/consent.ts:52-69`: `DO_NOT_TRACK=1` 或 `ORCA_TELEMETRY_DISABLED=1` 可停用.
  - [telemetry 文件](https://orca.dev/docs/telemetry): 收集版本, OS, 功能互動, agent 種類與 token 用量計數; 聲明不含 prompt, 回覆, terminal 輸出, repo 與 branch 名稱. 未逐一核對所有 event.
  - `cloud/README.md:3-7`: 手機與桌面經 relay 轉送 frame; `src/shared/remote-runtime/remote-runtime-sealed-frame.ts:1-40` 與 `cloud/packages/relay-contract/src/protocol-limits.ts:4` 顯示配對協定使用 E2EE frame. 未做密碼學審查.
  - [mobile 文件](https://orca.dev/docs/mobile): 只有 Relay 需要登入, LAN / Tailscale 可直連.
  - [bots security 文件](https://orca.dev/docs/bots/security): Slack, GitHub, Linear 與 webhook 走 Orca Cloud, 部分文字最多保留 7 天. 託管的 connector service 不在此 repo (`cloud/README.md`).
  - [usage tracking 文件](https://orca.dev/docs/agents/usage-tracking): 用量輪詢會使用既有 Claude Code 登入的 token; issue [#51777](https://github.com/stablyai/orca/issues/51777) 回報 per-account proxy 失效時該請求會改走其他路徑.
- 優勢: 單純本機使用時, 程式碼只會送往所選 agent 的模型供應商 (`推論`, 依文件與架構, 未抓封包驗證).
- 劣勢: telemetry 要自己關; bots 依賴原始碼不在此 repo 的託管 connector service.
- 結論: 本機加 Tailscale 的組合資料外流最少; bots 的 Slack / GitHub 內容另外評估.

### 既有 agent 設定的整合

- 證據:
  - `src/shared/settings/default-global-settings.ts:285` 與 `src/main/agent-hooks/installation/managed-agent-hook-startup.ts:10-29`: status hooks 預設開啟, app 啟動時自動安裝.
  - `src/main/agent-hooks/installation/managed-agent-hook-registry.ts:58-73`: 安裝對象包含 Claude, Codex, Antigravity, Grok, Hermes.
  - `src/main/claude/hooks/hook-settings.ts:47-64` 與 `claude-managed-hook-events.ts:13-67`: 寫入 `~/.claude/settings.json`, 涵蓋 `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `Stop` 等事件.
  - issue [#54621](https://github.com/stablyai/orca/issues/54621) (`1.4.285`, macOS): 同一段 script 在 Claude 設定內重複 15 次, 約 46 KB.
  - `src/main/claude/hooks/hook-settings.ts:285-295`: 已有使用者自訂 `statusLine` 時不覆寫; 空白時會填入 Orca 的版本.
  - `src/main/uninstall/orca-uninstall-cleanup.ts:67-70`: app 內建 uninstall 流程會列出並移除 Orca 在自身資料夾外加入的項目.
- 優勢: 換用不同 agent 時仍有一致的狀態, 通知與 resume.
- 劣勢: hooks 是 user-global, 在 Orca 之外開的 Claude session 也會載入; 與 [Claude-Mem](../memory/session/claude-mem.md) 這類 hook 工具並存時, 每次 tool call 會多一個 hook (`推論`, 未實測延遲).
- 結論: 安裝前備份 agent 設定; 移除時先跑 app 內的 uninstall, 不要直接刪 app.

### Worktree 工作流契合度

- 證據:
  - [worktrees 文件](https://orca.dev/docs/model/worktrees): 每個任務一個 worktree 與 branch; 刪除 worktree 會連同 branch 移除, 可能有未合併 commit 時保留 branch. 主 checkout 會以 `Default branch` 工作區出現在側欄.
  - 同文件: 新 worktree 缺少 gitignored 的相依與 secrets, 需設定 Shared Paths, `orca.yaml` 或 `.worktreeinclude`.
  - `skill-guides/orchestration.md:63-65`: worker 可用 `--worktree current` 留在目前工作區, 非 git 的 folder project 也支援.
  - [orchestration 文件](https://orca.dev/docs/cli/orchestration): 需在 Settings -> Experimental 啟用.
- 優勢: 多個 agent 改同一個 repo 時不會互相覆寫, 完成後逐一 review diff.
- 劣勢: 使用者全域規則是 `Work on master; no worktree/branch unless asked`; 留在主 checkout 就失去隔離, 只剩監看與 UI 的好處.
- 結論: 只有願意改用 branch 交付, 或常需平行改同一 repo 時, 才發揮最大價值.

### 資源用量與版本穩定度

- 證據:
  - issue [#29899](https://github.com/stablyai/orca/issues/29899) (open, Windows): 3 個以上 agent 並行時記憶體持續上升, UI 凍結並 crash; maintainer 表示當時無法重現, 後續已合併數個上限修正.
  - issue [#10928](https://github.com/stablyai/orca/issues/10928) (open, macOS, `1.4.159`): 一般使用時 RAM / CPU 偏高.
  - issue [#9576](https://github.com/stablyai/orca/issues/9576) (open, M4 Max, `1.4.146`): idle 時 GPU active 由約 2% 升到 49%. 這兩份回報版本較舊, 最新版是否仍如此 `未知`.
  - issue [#13171](https://github.com/stablyai/orca/issues/13171) (open): 更新時替換執行中的 `app.asar` 會造成 lazy chunk 損壞.
  - GitHub API (`2026-12-07`): `2026-11-20` 至 `2026-12-07` 有 25 個桌面版 release; `2026-11-30` 起約 2,669 個 commit; closed issues `10,170`; 前 6 名 contributor 各有 2,000 個以上 commit.
- 優勢: 修正速度快, 主要由多位核心成員維護, 不是單人專案.
- 劣勢: 每日更新代表行為常變, open issue 量大; Electron 本體的用量會疊加在每個 agent process 上.
- 結論: 本機 M4 / 16 GB 上先以 2 個 agent 實測, 再決定是否長駐.

## 細節 (Details)

- 安裝 (macOS): `brew install --cask stablyai/orca/orca`. 必須用完整名稱, 單寫 `orca` 是無關的 Plotly cask. 官方 tap 的版本為 `1.4.295` (`2026-12-07` via GitHub API); 主 repo 內的 `Casks/orca.rb` 停在 `1.3.24`, 不要拿來安裝.
- 系統需求: cask 標示 macOS Ventura 以上, 註解提到實際門檻為 `13.4`. Apple Silicon `.dmg` 約 266 MB.
- 其他平台: Windows, Linux (`.deb`, `.rpm`, AppImage), headless server tarball (x64 / arm64, 約 68 MB), iOS 與 Android app.
- 費用: 原始碼為 MIT, README 寫明 free and open source; agent 訂閱與雲端 VM 自付. `https://orca.dev/pricing` 回 404, 託管服務 (Relay, Bots) 日後是否收費 `未知`.
- 本機現況 (`2026-12-07`): 未安裝 (`/Applications`, PATH 與 Homebrew cask 都沒有). 既有 agent hooks 與 `statusLine` 是否會衝突 `未知`, 本次未讀取本機 agent 設定.
- 試用順序:
    1. 備份 `~/.claude/settings.json` 與其他 agent 的 hook 設定.
    2. onboarding 關閉 `Yolo mode`; Settings -> Privacy 關閉 `Share anonymous usage data`.
    3. 用非重要 repo 跑 2 個 agent, 執行 `orca diagnostics memory` 觀察用量.
- 查證範圍: 只讀原始碼 (commit `4a37f7e`), 官方文件與 issues; 未安裝也未執行, 效能數字都來自 issue 回報, `未實測`.

## 相關參考 (References)

- [OpenWhispr](openwhispr.md): 同 category 的 Electron app; 它負責語音輸入, Orca 負責 agent 執行與監看, 兩者不重疊 (Orca 另有內建 Dictation).
- [tokscale](../usage/tokscale.md): 只看 token 用量時較輕量的選擇, 可用 `--merge-worktrees` 合併 worktree 用量.
- [agent-desktop-macos](../skill/agent-desktop-macos.md): 只需要 macOS 桌面自動化時的 skill, 對應 Orca 的 Computer Use.
- [Orca 官方文件: ways to run](https://orca.dev/docs/ways-to-run)
- [Orca 官方文件: orchestration](https://orca.dev/docs/cli/orchestration)
- [Orca 官方文件: bots security](https://orca.dev/docs/bots/security)
- [Orca 官方文件: telemetry](https://orca.dev/docs/telemetry)
- [SECURITY.md](https://github.com/stablyai/orca/blob/main/.github/SECURITY.md)
