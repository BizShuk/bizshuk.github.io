---
id: 4.agents-and-tool-use-let-agent-execute-code-automatically-require-6daf7b
topic: 4.agents-and-tool-use
title: "Would you let an agent execute code automatically, or require a human approval step, and when"
asked_at: []
source_section: "Agents and Tool Use"
source_url: "https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864"
source_line: "1-1"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: 9fb83ee5872eaaf1fd76a749bccb22a64ed2e07a7ee828b5dedb8ba00fdb5f32
source_synced_at: 2026-09-22
---

# Would you let an agent execute code automatically, or require a human approval step, and when

## Question

Would you let an agent execute code automatically, or require a human approval step, and when

## Answer

### 1. 決策矩陣：自動執行 vs 人工審批 (Decision Matrix)
- **允許全自動執行的情境 (Autonomous Execution Permitted)**：
  - **純計算與唯讀分析**：無副作用的資料視覺化、數學計算、在記憶體中處理表格或轉換文字格式。
  - **完全沙盒化的無狀態環境**：拋棄式容器 (Ephemeral Container)，無宿主機網路存取權限、無敏感環境變數、磁碟於執行結束後自動銷毀。
  - **封閉式測試執行**：於隔離工作區內運行測試套件以驗證修復是否成功。
- **必須強制人工審批的情境 (Human Approval Required)**：
  - **觸及外部網路與通訊**：程式碼中包含向外部 API 發送 HTTP 請求或存取遠端伺服器。
  - **生產環境與持久化儲存變更**：直接修改正式資料庫、發布套件、更新生產環境基礎設施 (Terraform / K8s)。
  - **高特權指令**：包含特權提升 (sudo)、存取系統金鑰、修改系統設定檔。

### 2. 沙盒技術硬防禦 (Defense-in-Depth Sandboxing)
- 絕不在生產主機或具備一般權限的使用者進程中直接運行 `exec()` 或 `bash`。
- **微虛擬機與容器隔離 (MicroVMs & Sandboxes)**：
  - 採用 **gVisor (runsc)**、**Firecracker** 或 **Docker in gVisor**。
  - 嚴格限制 cgroups 配額 (CPU, Memory, PIDs)。
  - 設定 `seccomp` 與 `AppArmor` 限制可用 syscalls (禁止 `ptrace`、raw sockets 等)。
  - 預設停用網路介面 (`--network none`)，僅在明確需要時透過代理提供白名單存取。

### 3. 風險分級與彈性策略 (Tiered Policy & Progressive Trust)
- **初始狀態 (Conservative Default)**：所有寫入操作均需確認。
- **進階使用者自訂偏好**：例如 Claude Code / Cursor 的授權機制：使用者可針對特定工作目錄或特定指令類型 (如 `git status`, `npm test`) 設定「在此工作階段中自動允許」，但針對破壞性操作 (如 `rm -rf`, `git push --force`) 永遠維持強制審批。

## Sources

- LinkedIn: Surinder B. (Gen AI Developer) — *The Most Repeated AI Agent Questions in AI Engineer Interviews* (`pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`)

## Source

- Local assets: `pkg/ai/assets/IMG_4206.PNG`, `pkg/ai/assets/IMG_4207.PNG`
- Reference post: https://www.linkedin.com/feed/update/urn:li:activity:7440257380707364864
