# Infra / Platform / Cloud / SRE 深度技術架構與進階實戰指南

本指南為 [Infra Engineer Career Roadmap (README.md)](README.md) 的配套技術手冊, 完整覆蓋從 **Foundations (Junior/Mid)**, **Systems & Scale (Senior/Staff)** 到 **Strategy & Org Design (Principal/EM/Director)** 的核心技術原理, 生產級設定/程式碼對照, 以及涵蓋各職級的面試與 Grill-Me 題庫.

> 配合閱讀: [職涯階梯與檢核清單 (README.md)](README.md) · [互動式網頁版 (index.html)](index.html) · [個人履歷基準 (Resume.md)](../../resume/Resume.md)

---

## 目錄

1. [Foundations (Junior / Mid): Linux, 網路協定與自動化基石](#1-foundations-junior--mid-linux-網路協定與自動化基石)
   - [1.1 Linux Internals: 行程, 記憶體, 檔案系統與 cgroups v2](#11-linux-internals-行程-記憶體-檔案系統與-cgroups-v2)
   - [1.2 TCP/IP, DNS 與 HTTP/TLS 除錯全鏈路](#12-tcpip-dns-與-httptls-除錯全鏈路)
   - [1.3 容器化, CI/CD 與 Terraform IaC 實務](#13-容器化-cicd-與-terraform-iac-實務)
   - [1.4 監控告警衛生與 On-Call Runbook 規範](#14-監控告警衛生與-on-call-runbook-規範)
2. [Systems & Scale (Senior / Staff): K8s, 分散式資料層, 可觀測性與 IDP](#2-systems--scale-senior--staff-k8s-分散式資料層-可觀測性與-idp)
   - [2.1 Kubernetes Control Plane 與網路資料面 (CNI / eBPF / Ingress)](#21-kubernetes-control-plane-與網路資料面-cni--ebpf--ingress)
   - [2.2 分散式儲存, 資料庫高可用與跨區容災](#22-分散式儲存-資料庫高可用與跨區容災)
   - [2.3 現代可觀測性體系與 Multi-Window Burn-Rate SLO](#23-現代可觀測性體系與-multi-window-burn-rate-slo)
   - [2.4 Multi-Region HA, Chaos Engineering, 容量規劃與 IDP Golden Paths](#24-multi-region-ha-chaos-engineering-容量規劃與-idp-golden-paths)
3. [Strategy & Org Design (Principal / EM / Director): 財務, 治理與組織拓撲](#3-strategy--org-design-principal--em--director-財務-治理與組織拓撲)
   - [3.1 FinOps 與雲端單位經濟模型 (Unit Economics)](#31-finops-與雲端單位經濟模型-unit-economics)
   - [3.2 Build vs. Buy vs. Managed 決策矩陣](#32-build-vs-buy-vs-managed-決策矩陣)
   - [3.3 可靠性治理, Error Budget 政策與 Incident Command (ICS)](#33-可靠性治理-error-budget-政策與-incident-command-ics)
   - [3.4 Platform-as-a-Product, DORA 指標與多年期遷移戰略](#34-platform-as-a-product-dora-指標與多年期遷移戰略)
   - [3.5 組織拓撲, 招聘定級與 CAPEX/OPEX 預算編列](#35-組織拓撲-招聘定級與-capexopex-預算編列)
4. [實戰架構案例與生產設定對照 (Case Studies & Config Comparisons)](#4-實戰架構案例與生產設定對照-case-studies--config-comparisons)
   - [4.1 Kubernetes 生產強化清單 vs. 常見脆弱配置](#41-kubernetes-生產強化清單-vs-常見脆弱配置)
   - [4.2 Multi-Window Burn-Rate SLO 告警與 Terraform State 隔離模式](#42-multi-window-burn-rate-slo-告警與-terraform-state-隔離模式)
   - [4.3 多區域 Cell/Shard 雙活容災與 Go 彈性客戶端模式](#43-多區域-cellshard-雙活容災與-go-彈性客戶端模式)
5. [全職級面試與 Grill-Me 題庫 (Q1 - Q15, 含評分標準)](#5-全職級面試與-grill-me-題庫-q1---q15-含評分標準)

---

## 1. Foundations (Junior / Mid): Linux, 網路協定與自動化基石

### 1.1 Linux Internals: 行程, 記憶體, 檔案系統與 cgroups v2

Infra 工程師的排障深度決定了事故恢復速度. Junior 往往只看 `top` 百分比, Mid 以上必須能區分"CPU 算力不足"與"I/O 阻塞或 cgroup 節流".

| 子系統 | 關鍵機制與常見誤區 | 實戰診斷指標與指令 |
| --- | --- | --- |
| **行程排程 (Scheduler)** | Linux Load Average 包含 `R` (Running) 與 `D` (Uninterruptible Sleep, 多為磁碟/NFS 阻塞). Load 高但 CPU % 低代表系統卡在 I/O, 加 CPU 無效. | `vmstat 1`, `pidstat -u -w 1`, `ps aux \| awk '$8 ~ /D/'` |
| **記憶體管理 (Memory)** | `VSZ` 僅為虛擬位址保留, `RSS` 才是實際駐留物理記憶體; Linux 會利用空閒 RAM 做 `Page Cache` 加速讀寫, 故 `free` 欄位低不代表缺記憶體, 要看 `available`. OOM Killer 依 `oom_score` 殺進程. | `free -m`, `cat /proc/<pid>/status`, `dmesg -T \| grep -i oom` |
| **檔案系統與 FD** | 磁碟空間沒滿 (`df -h`) 卻報 `No space left on device`, 常見元兇是 `inode` 耗盡 (`df -i`) 或已刪除檔案仍被進程開啟佔用 (`lsof +L1`). 檔案描述符 (`ulimit -n`) 耗盡會導致 `Too many open files` 無法建連線. | `df -i`, `lsof +L1`, `iostat -xz 1` (`await` 與 `%util`), `ss -s` |
| **cgroups v2 & Namespaces** | 容器並不是獨立 VM. Namespace 提供視圖隔離 (`pid`, `net`, `mnt`, `ipc`, `uts`, `user`), `cgroups v2` 控制資源上限. 經典陷阱: `cpu.max` (CFS Quota) 在 100ms 週期內耗盡即遭強制節流 (`nr_throttled`), 即使宿主人 CPU 很閒, P99 延遲也會暴衝. | `/sys/fs/cgroup/cpu.stat`, `memory.current` vs `memory.max`, `memory.peak` |

### 1.2 TCP/IP, DNS 與 HTTP/TLS 除錯全鏈路

一次看似簡單的 `502 Bad Gateway` 或間歇性 5 秒超時, 90% 源自這四層:

1. **TCP 連線建立與關閉**:
   - **SYN Backlog 溢位**: 瞬時高併發下若 `somaxconn` 與 `tcp_max_syn_backlog` 過小, SYN 封包被靜默丟棄或觸發 `1s -> 3s` 指數退避重傳.
   - **`TIME_WAIT` 堆積與 Port 耗盡**: 短連線 client 在高 QPS 下會消耗完本地 `ip_local_port_range` (預設約 28,232 個 ephemeral ports). 解法是啟用 HTTP/gRPC Keep-Alive 連線池與複用, 而非盲目開 `tcp_tw_recycle` (已在 Linux 4.12 移除且破壞 NAT).
   - **MTU 與黑洞路由 (PMTU Blackhole)**: VPN/Overlay 封裝 (VXLAN/Geneve) 會吃掉 50B 標頭, 若中間設備阻擋 ICMP `Fragmentation Needed`, 大封包連線會建立成功卻在傳 payload 時卡死.
2. **DNS 解析與 K8s `ndots:5` 陷阱**:
   - Kubernetes Pod 預設 `/etc/resolv.conf` 帶 `options ndots:5`. 查詢外部網域如 `api.stripe.com` (只有 2 個點, `< 5`), glibc 會依序先嘗試拼接 4 個 search domain (`default.svc.cluster.local` 等) 再查真實根網域, 導致 1 次請求觸發 5-8 次 DNS 查詢, CoreDNS 負載暴增並偶發 5 秒超時 (conntrack UDP race).
   - **解法**: 外部 FQDN 結尾加點 (`api.stripe.com.`), 或透過 Pod `dnsConfig` 設 `ndots: "2"`, 並啟用 `NodeLocal DNSCache`.
3. **HTTP/1.1 vs. HTTP/2 vs. HTTP/3 (QUIC) 與 TLS**:
   - HTTP/1.1 靠多條 TCP 連線並行但有 Head-of-Line (HoL) Blocking; HTTP/2 多路複用 (Multiplexing) 單條 TCP 連線, 但在微服務 gRPC 中若只建一條長連線, 反而可能導致單一 L4 負載均衡節點過載 (須靠 L7 Envoy/Proxy 或 client-side load balancing 解決).
   - TLS 1.3 將握手縮減為 `1-RTT` (甚至 `0-RTT`, 但 `0-RTT` 有重放攻擊風險, 不可用於非冪等寫入). mTLS 雙向認證在 Service Mesh 與 Zero-Trust 環境已是標配, 必須自動化輪換憑證 (cert-manager / SPIFFE).

### 1.3 容器化, CI/CD 與 Terraform IaC 實務

- **容器映像衛生**: 使用 **Multi-stage build** 把編譯器留在 build stage, 運行環境使用 `distroless` 或精簡映像 + 非 `root` UID (`USER 65532`), 配合 Trivy / Grype 掃描 CVE. 禁止在映像內打包密鑰 (`.env`, private key).
- **CI/CD 安全護欄**: 嚴格分離 CI (建置, 單元測試, SAST, 映像簽章) 與 CD (環境變更, Canary/Blue-Green 發佈, 健康檢查自動回滾).
- **Terraform State 生命週期**:
  - 永遠使用遠端後端 (如 S3 + DynamoDB Lock 或 GCS / Terraform Cloud), 禁止將 `.tfstate` 提交進 Git (內含敏感資源屬性).
  - 遵循環境與爆炸半徑隔離: **Base Network -> Data/Stateful -> Compute/EKS -> App Config** 分層拆 State, 避免改動一個測試 SG 意外觸發核心資料庫重建.
  - 透過 `terraform plan` 在 PR 審查並偵測 Drift (有人手動改了 Console 設定).

### 1.4 監控告警衛生與 On-Call Runbook 規範

- **Symptom-based vs. Cause-based Alerting**: 只有**直接影響或即將影響用戶體驗的症狀** (如錯誤率飆高, 延遲超標, Error Budget 急劇燃燒) 才發 Pager 叫醒人; CPU 80% 或單台 Disk 75% 屬於 Cause/Warning, 進 Slack 或 Ticket 即可.
- **合格 Runbook 的 5 個必要欄位**:
  1. **Alert Meaning & Impact**: 這個告警代表什麼, 哪些用戶/業務受損?
  2. **Immediate Triage (前 5 分鐘)**: 直接可貼上執行的 `kubectl` / `promql` / 日誌查詢指令與判讀基準.
  3. **Mitigation / Stop the Bleeding**: 優先止血手段 (降級開關, 回滾版本, 擴容, 切流量), **止血永遠優先於找根因**.
  4. **Verification**: 如何確認系統已經恢復正常?
  5. **Escalation Path**: 若 15 分鐘無效該升級給哪個 Owner / 群組.

---

## 2. Systems & Scale (Senior / Staff): K8s, 分散式資料層, 可觀測性與 IDP

### 2.1 Kubernetes Control Plane 與網路資料面 (CNI / eBPF / Ingress)

在 Senior/Staff 層級, 不能只會寫 Deployment YAML, 必須理解控制面瓶頸與封包路徑:

- **Control Plane 穩定性關鍵**:
  - **`etcd`**: 依賴 Raft 共識, 對磁碟寫入延遲 (`fsync` p99 < 10 ms) 極度敏感. 必須放在獨立高速 NVMe SSD, 定期自動壓縮 (`auto-compaction`) 與 `defrag`, 並設好 DB size quota (預設 2GB, 建議不超過 8GB).
  - **`kube-apiserver` List/Watch 風暴**: 叢集上千節點時, 劣質 Operator 或 DaemonSet 重啟若同時發起全量 `LIST Pods`, 會讓 APIServer OOM. 需善用 Priority and Fairness (APF) 限流, Protobuf 編碼與 Informer 本地快取.
- **CNI 與資料面演進 (`iptables` -> `IPVS` -> `eBPF` Cilium)**:
  - 傳統 `kube-proxy` 使用 `iptables` 循序比對規則 ($O(N)$ 複雜度), 當 Service 超過 5,000 個時延遲與規則重載開銷急遽惡化.
  - `IPVS` 改用雜湊表達到 $O(1)$ 查表, 但仍走完整 Linux Netfilter Conntrack 路徑.
  - **`eBPF` (如 Cilium)**: 直接在 kernel socket (`sockops`) 與 TC/XDP 層攔截並轉發封包, 繞過 `iptables` 與多餘協定棧切換, 並支援 L7 策略與無 sidecar 的高性能可觀測性 (Hubble).
- **高可用排程防呆**: 關鍵無狀態服務必須配置 `PodDisruptionBudget (PDB)` (`minAvailable` 或 `maxUnavailable`) 與 `topologySpreadConstraints` (跨 AZ / 跨 Node 均勻打散), 否則 Node 維護或 Spot 回收會瞬間清空所有副本.

### 2.2 分散式儲存, 資料庫高可用與跨區容災

對標大規模線上系統 (如 ByteDance 錢包 `5M QPS` 全球 / `2M QPS` 單 DC 經驗):

- **複製拓撲與一致性取捨**:
  - **非同步複製 (Async)**: 寫入主庫即回應, 延遲最低但主庫故障時 `RPO > 0` (可能丟資料).
  - **半同步複製 (Semi-Sync, 如 MySQL Semi-Sync / Raft Majority)**: 至少一個從庫或半數節點落盤才回應, 兼顧 `RPO = 0` 與可用性, 適合金融帳務與核心 Metadata, 代價是跨 AZ 須承擔 `1-3 ms` RTT; 絕對避免讓跨洲 (`100-200 ms` RTT) 進入同步寫入路徑.
- **分片 (Sharding) 與熱點治理**:
  - 分片鍵選擇決定系統壽命: 例如錢包資料以 `user_id` 為主分片鍵, 特殊大盤或平台帳戶以 `order_id` 或加鹽 (Salting: `user_id + hash_bucket`) 打破單一行鎖與單一分片 IOPS 天花板.
  - **連線池與連接數風暴**: 千個微服務 Pod 直連 MySQL 會撐爆 `max_connections`. 必須在資料層前掛 Proxy (ProxySQL / Vitess / PgBouncer) 做交易級多路複用與讀寫分離.
- **備份, PITR 與真實 DR 演練**:
  - "沒有經過還原測試的備份等於沒有備份". 生產環境必須結合全量快照 + 連續 Binlog/WAL 歸檔實現任意時間點還原 (PITR), 並每季定期在隔離環境實測 `RPO` 與 `RTO`.

### 2.3 現代可觀測性體系與 Multi-Window Burn-Rate SLO

可觀測性三大支柱 (Metrics, Logs, Traces) 必須透過 `trace_id` 與 `service` 標籤串聯:

- **指標方法論**:
  - **RED** (面向請求服務): **R**ate (每秒請求數), **E**rrors (錯誤率), **D**uration (延遲分佈 P50/P95/P99).
  - **USE** (面向基礎資源): **U**tilization (使用率), **S**aturation (排隊飽和度, 如 CPU run queue / disk queue), **E**rrors (硬體/驅動錯誤).
- **OpenTelemetry (OTel) 與採樣策略**:
  - **Head-based Sampling**: 入口即決定是否採樣 (如 1%), 成本低但會漏掉偶發慢查詢或 500 錯誤.
  - **Tail-based Sampling**: 在 OTel Collector 緩存完整 Trace, 針對 `status=ERROR` 或 `latency > 500ms` 100% 保留, 正常請求按 1% 抽樣, 兼具故障保真度與儲存成本控制.
- **高基數 (High Cardinality) 防爆**:
  - 永遠禁止把無界變數 (`user_id`, `order_id`, `request_uuid`, 帶參數的原始 URL) 放進 Prometheus Metric Label, 否則 Time-Series 數量爆炸會直接打掛 TSDB 記憶體; 該類欄位應留在 Logs (Loki) 或 Traces (Tempo/Jaeger).
- **Multi-Window, Multi-Burn-Rate SLO 告警**:
  - 若目標為 `99.9%` 可用性 (每月 Error Budget 為 `43.2` 分鐘):
  - **Fast Burn (Page 叫醒)**: 1 小時內消耗 2% 月預算 (Burn Rate = `14.4x`), 且同時檢查過去 `5m` 與 `1h` 窗口皆達標, 避免毛刺誤報與告警遲遲不恢復.
  - **Slow Burn (Ticket 追蹤)**: 6 小時內消耗 5% 月預算 (Burn Rate = `6x`), 用 `30m` 與 `6h` 雙窗口觸發工單而非半夜叫醒.

### 2.4 Multi-Region HA, Chaos Engineering, 容量規劃與 IDP Golden Paths

- **Multi-Region 架構選擇**:
  - **Active-Passive (主備)**: 成本低, 架構簡單, 切換需數分鐘到數十分鐘 (`RTO > 0`), 常見陷阱是備區長期無真實流量, 切換時才發現設定漂移或冷快取壓垮資料庫 (Thundering Herd).
  - **Active-Active / Cell-Based (單元化雙活)**: 按 `region` / `fiat_currency` / `user_cohort` 把用戶釘在 Home Cell/Region, 同城雙活跨 AZ 同步落盤, 異地僅做非同步災備與合規邊界同步, 將單區故障爆炸半徑限制在單一 Cell.
- **容量規劃 (Capacity Planning)**:
  - 不要等流量暴衝才擴容. 建立 **資源模型 (`CPU/Mem/IOPS per 1k QPS`)** + **飽和點壓測 (Load Testing)**: 至少在生產鏡像環境壓測 **2x 單 DC 峰值流量**, 辨識最先飽和的瓶頸 (連線池? DB IOPS? NAT Gateway 頻寬?) 並規劃 Headroom (如預留 N+2 節點容錯).
- **混沌工程 (Chaos Engineering)**:
  - 先定義 **Steady-State Hypothesis (穩態假設, 如 SLO 錯誤率 < 0.05%)**, 設定明確 **Blast Radius 上限與一鍵中止開關**, 再注入故障 (斷開 AZ 網路, 注入 200ms 延遲, 殺掉核心 Pod), 驗證系統自動降級與無人工介入的自癒能力.
- **Internal Developer Platform (IDP) Golden Paths**:
  - Staff 級平台不是"寫文件教大家怎麼配 500 行 YAML", 而是打造"**鋪好的黃金大道 (Paved Road)**": 一鍵建置服務模板 (含 CI/CD, Argo CD GitOps, 預設 RED 儀表板, mTLS 與 Secret 注入).
  - **關鍵設計原則**: Golden Path 要讓"做對的事最省力", 同時保留受控的 **Escape Hatch (逃生口)** 讓特殊業務團隊能自訂覆寫, 避免平台變成官僚阻礙.

---

## 3. Strategy & Org Design (Principal / EM / Director): 財務, 治理與組織拓撲

### 3.1 FinOps 與雲端單位經濟模型 (Unit Economics)

高階 Infra 領導者看的不是"這個月 AWS 帳單多少錢", 而是 **Unit Economics (單位經濟成本)**:

- **核心指標**: `Cost per 1M Requests`, `Cost per Active User`, `GPU Cost per 1M Inference Tokens`, `Infra Cost as % of Gross Revenue`. 若流量漲 3 倍而成本只漲 1.5 倍, 即使總帳單上升, Infra 團隊依然是大功臣.
- **四大技術省錢槓桿 (按 ROI 排序)**:
  1. **架構與流量拓撲優化**: 消除無謂跨 AZ 資料傳輸費 (`$0.01-$0.02/GB`, 在高流量微服務與 Kafka 叢集往往佔帳單 20-35%!), 啟用 Topology-Aware Routing 優先同 AZ 通訊, 用 VPC Gateway Endpoint 取代 NAT Gateway 存取 S3/DynamoDB.
  2. **Right-Sizing 與閒置清理**: 用 VPA / Kubecost 分析 Request vs. Actual Usage (多數公司存在 40% 以上過度申請), 清理孤兒 EBS Volumes, 舊 Snapshot 與過期 Logs.
  3. **算力彈性化 (Spot / Preemptible + Karpenter)**: 無狀態運算與批次/ML 推論訓練優先跑在 Spot/Preemptible 實例, 結合快速節點置換把算力單價砍 60-70%.
  4. **承諾折扣 (Commitments)**: 穩態基線流量透過 Compute Savings Plans / Reserved Instances 覆蓋 60-75%, 留 25-40% 給彈性擴縮與架構演進空間.
- **Showback -> Chargeback**: 先推行 Showback (讓每個產品線透明看見自己花了多少錢與閒置率), 再進入預算歸屬與 Chargeback, 避免業務線把成本外部化給 Infra 買單.

### 3.2 Build vs. Buy vs. Managed 決策矩陣

| 選項 | 適用情境 | 隱藏成本與風險 |
| --- | --- | --- |
| **Managed Cloud (RDS, EKS, Confluent Cloud)** | 非公司核心差異化能力, 團隊規模小, 需要極快上市時間 (Time-to-Market). | 單價較高, 大流量下邊際成本陡增, Vendor Lock-in, 底層參數受限. |
| **Buy (商業 SaaS 如 Datadog, PagerDuty)** | 垂直領域成熟度極高, 自研無法在 1 年內追上體驗 (如 On-call 排班與 APM). | 授權費隨節點/數據量線性或指數暴漲 (如 Datadog Custom Metrics 帳單驚嚇). |
| **Build (自建開源或內部平台)** | 屬公司核心競爭力或規模大到邊際成本極高 (如 ByteDance 級別自研分片/跨 DC 通道, TSMC 自研 GPU 排程器). | **必須算入全生命週期人力 TCO**: `3 位 Senior 維護一套系統 = 每年 $600K-$1M+ 隱性成本` (含升級, 補丁, On-call). |

> **Principal 黃金法則**: 評估 Build vs. Buy 時必須計算 **3-Year TCO = (人年薪資 x 人數 x 3) + 基礎設施費 + 遷移/退場成本**, 而非只比較雲端帳單與開源軟體免費授權.

### 3.3 可靠性治理, Error Budget 政策與 Incident Command (ICS)

- **Error Budget 契約化**: Reliability 不是 SRE 一組人的責任, 而是 Product 與 Engineering 共同簽署的契約.
  - 當月剩餘 Error Budget > 20%: 產品團隊全速發佈新功能.
  - 當月 Error Budget 耗盡 (`<= 0%`): 自動觸發 **Feature Freeze (非安全/可靠性修補禁止上線)**, 直到補回足夠測試, 回滾機制或架構加固並通過評審, 藉此消除"SRE 永遠在擋發佈"的情緒對立.
- **Incident Command System (ICS) 分工**: 重大事故 (Sev1/Sev0) 嚴禁所有人擠在同一個頻道亂改設定:
  - **IC (Incident Commander)**: 掌控全局節奏, 分派任務, 決定止血/回滾決策, **不親自敲終端機指令**.
  - **Ops Lead (技術主攻)**: 帶領相關領域工程師執行排查與止血動作.
  - **Comms Lead (內外溝通)**: 定時 (每 15-30 分鐘) 更新 Status Page, 向高層與客服同步影響範圍與 ETA.
  - **Scribe (紀錄官)**: 即時標記關鍵時間軸與指令變更, 成為事後 Blameless Postmortem 的事實來源.

### 3.4 Platform-as-a-Product, DORA 指標與多年期遷移戰略

- **把內部平台當產品經營**: 開發者是你的客戶. 追蹤內部採用率, NPS, Ticket 減少量, 與 **DORA 四大指標**:
  1. **Deployment Frequency (部署頻率)**
  2. **Lead Time for Changes (從 Commit 到上線耗時)**
  3. **Change Failure Rate (變更失敗率)**
  4. **Time to Restore Service (MTTR)**
- **多年期機房 / 雲端遷移戰略 (Strangler Fig + Compliance-Driven Migration)**:
  - 大規模資料中心或跨雲遷移絕對禁止"Big Bang 停機一夜切換".
  - 正確四步曲: **(1) 雙寫與影子讀 (Shadow Read/Traffic)** -> **(2) 增量資料對帳校驗 (Reconciliation)** -> **(3) 按用戶/區域切分灰階切流 (Canary by Cohort/Region)** -> **(4) 平台化收斂 (如將合規遷移抽象為統一 Data SDLC, 讓後續業務線開箱即用)**.

### 3.5 組織拓撲, 招聘定級與 CAPEX/OPEX 預算編列

參考 *Team Topologies* 在中大型工程組織的 Infra 演進模式:

1. **小型新創 (10-30 名工程師)**: 1 個統一的 Platform/Infra 小組 (2-4 人), 高度依賴託管雲服務 (Managed PaaS/DB), 避免過早自建 K8s Control Plane.
2. **成長期 (30-150 名工程師)**: 拆分為 **Platform Team** (建置 IDP, CI/CD, K8s 底座, 服務內部開發者) + **SRE / Reliability Team** (負責核心穩定性標準, 可觀測性, 容量規劃, 可採 Embedded 模式派駐高風險業務線).
3. **大規模組織 (150+ 名工程師)**: 進一步細分為 **Core Infra / Compute & Network** (機房, K8s 底座, 算力排程), **Data Infrastructure** (分散式 DB, MQ, Streaming), **Developer Platform (IDP)** 與 **Production SRE / Incident Command**.
4. **CAPEX vs. OPEX 財務語言 (向 CFO/VP 溝通)**:
   - **OPEX (營運支出)**: 雲端隨需付費 (AWS/GCP 帳單), SaaS 訂閱, 人力薪資 — 立即計入當期費用, 適合彈性與不確定業務.
   - **CAPEX (資本支出)**: 自購機房伺服器, GPU 叢集, 光纖設備 — 分 3-5 年折舊攤提. 當穩態算力/GPU 使用率長期高於 70% 且業務可預測 3 年以上時, Director 須能算出雲端 OPEX vs. 機房/託管 CAPEX 的折現回收期 (Payback Period) 與毛利率影響.

---

## 4. 實戰架構案例與生產設定對照 (Case Studies & Config Comparisons)

### 4.1 Kubernetes 生產強化清單 vs. 常見脆弱配置

以下對比 Junior 常寫的脆弱 Deployment 與 Senior/Staff 級別具備抗脆弱性 (Anti-fragile) 的生產配置:

```yaml
# [Anti-Pattern] 脆弱配置: 無資源邊界(易被 OOM 或 Neighbour 搶死), 無探針, 單副本無 PDB, 無反親和性
apiVersion: apps/v1
kind: Deployment
metadata:
  name: payment-api-naive
spec:
  replicas: 2
  template:
    spec:
      containers:
        - name: app
          image: registry.internal/payment-api:latest # 禁忌: 使用 mutable :latest
          ports:
            - containerPort: 8080
```

```yaml
# [Production Standard] Senior/Staff 強化配置: 消除 CPU Throttling 陷阱 + 跨 AZ 打散 + 優雅終止 + PDB
apiVersion: apps/v1
kind: Deployment
metadata:
  name: payment-api
spec:
  replicas: 6
  strategy:
    type: RollingUpdate
    rollingUpdate: { maxSurge: 25%, maxUnavailable: 0 } # 零容量降級滾動更新
  selector:
    matchLabels: { app: payment-api }
  template:
    metadata:
      labels: { app: payment-api }
    spec:
      terminationGracePeriodSeconds: 45
      securityContext:
        runAsNonRoot: true
        runAsUser: 65532
        seccompProfile: { type: RuntimeDefault }
      topologySpreadConstraints:
        - maxSkew: 1
          topologyKey: topology.kubernetes.io/zone # 強制跨 AZ 均勻分佈
          whenUnsatisfiable: DoNotSchedule
          labelSelector:
            matchLabels: { app: payment-api }
      containers:
        - name: app
          image: registry.internal/payment-api:v2.14.3@sha256:9f8a... # 鎖定不可變 Digest
          resources:
            requests: { cpu: "500m", memory: "512Mi" }
            limits:
              memory: "512Mi" # 記憶體嚴格對等, 防範不確定性驅逐; 延遲敏感服務可不設 CPU Limit 防 CFS Throttling
          readinessProbe:
            httpGet: { path: /readyz, port: 8080 }
            periodSeconds: 5
            failureThreshold: 2
          lifecycle:
            preStop:
              exec:
                command: ["/bin/sh", "-c", "sleep 5"] # 等待 EndpointSlice / Envoy 摘除流量後再關機
---
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: payment-api-pdb
spec:
  minAvailable: "80%" # 阻止 Node Drain / 維護同時驅逐過多副本
  selector:
    matchLabels: { app: payment-api }
```

### 4.2 Multi-Window Burn-Rate SLO 告警與 Terraform State 隔離模式

**1. Prometheus Multi-Window Multi-Burn-Rate Rule (目標 SLO = 99.95%, 月錯誤預算 = 0.05%)**:

```yaml
groups:
  - name: slo-wallet-api-burn-rate
    rules:
      # Page 級別緊急告警: 1h 內燒掉 2% 月預算 (Burn Rate = 14.4x), 且最近 5m 仍在燃燒
      - alert: WalletApiHighErrorBudgetBurnCritical
        expr: |
          (
            sum(rate(http_requests_total{service="wallet-api",code=~"5.."}[1h]))
            /
            sum(rate(http_requests_total{service="wallet-api"}[1h]))
          ) > (14.4 * 0.0005)
          and
          (
            sum(rate(http_requests_total{service="wallet-api",code=~"5.."}[5m]))
            /
            sum(rate(http_requests_total{service="wallet-api"}[5m]))
          ) > (14.4 * 0.0005)
        for: 2m
        labels:
          severity: page
          team: core-wallet-sre
        annotations:
          summary: "Wallet API burning >14.4x error budget (2% in 1h)"
          runbook: "https://runbooks.internal/wallet-api/high-error-budget-burn"

      # Ticket 級別慢燃燒告警: 6h 內燒掉 5% 月預算 (Burn Rate = 6x), 避免半夜誤叫醒
      - alert: WalletApiErrorBudgetBurnSlow
        expr: |
          (
            sum(rate(http_requests_total{service="wallet-api",code=~"5.."}[6h]))
            /
            sum(rate(http_requests_total{service="wallet-api"}[6h]))
          ) > (6 * 0.0005)
          and
          (
            sum(rate(http_requests_total{service="wallet-api",code=~"5.."}[30m]))
            /
            sum(rate(http_requests_total{service="wallet-api"}[30m]))
          ) > (6 * 0.0005)
        for: 5m
        labels:
          severity: ticket
```

**2. Terraform Blast-Radius 隔離與 State 鎖定結構**:

```text
infra-iac/
├── live/
│   ├── prod-ap-southeast-1/
│   │   ├── 00-network/          # VPC, Subnets, Transit Gateway (極少變動)
│   │   ├── 10-data/             # RDS/MySQL Shards, Redis, MSK (高風險 stateful)
│   │   ├── 20-eks-cluster/      # Control plane, Karpenter NodePools
│   │   └── 30-platform-addons/  # Cilium, Argo CD, OTel Collector, External-Secrets
│   └── staging-ap-southeast-1/  # 同結構低配版, 先於 prod 執行 plan/apply
└── modules/                     # 版本化模組 (Git Tag v1.x.x), 嚴禁 prod 直接引用 main 分支
```

### 4.3 多區域 Cell/Shard 雙活容災與 Go 彈性客戶端模式

在高可用跨 DC 架構中, 一個服務層與資料層必須聯防 **Retry Storm (重試風暴)** — 當下游 DB/RPC 開始過載時, 無節制的重試會把 10% 的故障瞬間放大為 300% 的雪崩流量:

```go
// Go: 結合 Context Deadline, Jittered Backoff 與 Retry Budget 的生產級防雪崩模式
package resilience

import (
	"context"
	"errors"
	"math/rand/v2"
	"sync/atomic"
	"time"
)

type RetryBudget struct {
	tokens atomic.Int64 // 限制重試請求不得超過總正常流量的固定比例 (如 10%)
}

func (b *RetryBudget) RecordSuccess() {
	if b.tokens.Load() < 1000 {
		b.tokens.Add(1) // 每 10 次成功才允許補充重試額度, 防止故障時無限重試
	}
}

func (b *RetryBudget) TryConsumeRetry() bool {
	for {
		cur := b.tokens.Load()
		if cur < 10 {
			return false // 額度耗盡: 快速失敗 (Fail-Fast), 保護下游恢復
		}
		if b.tokens.CompareAndSwap(cur, cur-10) {
			return true
		}
	}
}

func CallWithBoundedRetry(ctx context.Context, budget *RetryBudget, fn func(context.Context) error) error {
	var lastErr error
	baseDelay := 20 * time.Millisecond

	for attempt := 0; attempt < 3; attempt++ {
		if err := ctx.Err(); err != nil {
			return err
		}
		// 為單次嘗試加上上限 Timeout, 避免單次慢請求耗光上游整個 Deadline
		attemptCtx, cancel := context.WithTimeout(ctx, 150*time.Millisecond)
		err := fn(attemptCtx)
		cancel()

		if err == nil {
			budget.RecordSuccess()
			return nil
		}
		lastErr = err
		if !isTransient(err) || !budget.TryConsumeRetry() {
			return lastErr
		}
		// Full Jitter 指數退避: 打散同時重試的波峰 (Thundering Herd)
		maxWait := baseDelay << attempt
		jitter := time.Duration(rand.Int64N(int64(maxWait)))
		select {
		case <-time.After(jitter):
		case <-ctx.Done():
			return ctx.Err()
		}
	}
	return lastErr
}

func isTransient(err error) bool {
	return errors.Is(err, context.DeadlineExceeded) // 生產實務中僅對冪等請求與瞬時網路超時重試
}
```

---

## 5. 全職級面試與 Grill-Me 題庫 (Q1 - Q15, 含評分標準)

本題庫覆蓋 Junior -> Director 全職級核心考點, 並在最後附帶對齊 [Resume.md](../../resume/Resume.md) 的實戰深挖題 (Grill-Me).

### Q1 [Junior] Linux 機器"CPU 使用率只有 15%, 但 Load Average 卻飆到 40+, SSH 幾乎卡死", 請問可能原因與排查順序?
- **Model Answer**: Load Average 統計的是"等待 CPU 的 Runnable (`R`)"加上"等待不可中斷 I/O 的 Uninterruptible Sleep (`D`)"行程數. CPU 使用率低但 Load 極高, 幾乎確定系統卡在大量的 `D` 狀態行程 (例如本地磁碟硬體故障, I/O queue 塞滿, 或掛載的 NFS/EFS 遠端儲存失聯). 排查步驟: (1) `vmstat 1` 看 `r` vs `b` (blocked) 欄位與 `wa` (iowait); (2) `ps aux | awk '$8 ~ /D/'` 找出卡死的進程與 WCHAN; (3) `iostat -xz 1` 檢查磁碟 `await` 與 `%util` 是否 100%, 或檢查 `dmesg -T` 是否有硬體/NFS timeout 報錯.
- **Evaluation Rubric**:
  - `Pass`: 知道 Load Average 不等於 CPU 使用率, 能提及 I/O wait 或磁碟滿載.
  - `Strong Hire`: 準確指出 `D`-state (Uninterruptible Sleep) 機制, 並給出 `vmstat` / `iostat` / `ps` / `dmesg` 的分層定位順序.
  - `Red Flag`: 回答"Load 40 就是 CPU 不夠, 直接升規格加核心數".

### Q2 [Junior] 一個容器服務偶發報錯 `Too many open files` 或連線第三方 HTTPS API 失敗, 你如何系統性排查?
- **Model Answer**: 先區分兩個問題: `Too many open files` 代表行程或系統層級檔案描述符 (FD) 耗盡, 因為在 Linux 中每個 TCP Socket, 管線與開啟的檔案都消耗 FD. 使用 `lsof -p <pid> | wc -l` 與 `cat /proc/<pid>/limits` 檢查 `Max open files` 與當前開啟量, 常見根因是程式沒 `defer resp.Body.Close()` 導致連線洩漏. 針對 HTTPS 失敗, 依序用 `dig` / `nslookup` 驗 DNS, 用 `nc -zv` 或 `ss` 驗 TCP 連通性, 用 `curl -v` 或 `openssl s_client -connect host:443 -servername host` 驗證 TLS 憑證鏈, SNI 與過期時間.
- **Evaluation Rubric**:
  - `Pass`: 會查 `ulimit -n` 與使用 `curl -v` 看 TLS 報錯.
  - `Strong Hire`: 理解 Socket 即 FD 並知道連線洩漏 (`CLOSE_WAIT` 堆積) 關聯, 分層 (DNS -> TCP -> TLS) 檢查不跳步.
  - `Red Flag`: 只會重啟容器, 完全無法解釋 DNS/TCP/TLS 哪一層壞掉.

### Q3 [Mid] 線上 Kubernetes Pod 頻繁出現 `OOMKilled (Exit Code 137)`, 但看宿主人 Node 記憶體還剩 50%, 且這服務以前沒事. 為什麼?
- **Model Answer**: `Exit Code 137` (`128 + 9 SIGKILL`) 在容器環境多數是 `cgroup` 記憶體超過 Pod 自身設定的 `resources.limits.memory`, 而非整個宿主人耗盡記憶體, 所以 Node 看起來很閒. 排查順序: (1) `kubectl describe pod` 確認 `Last State: Terminated, Reason: OOMKilled`, 再查宿主人 `dmesg` 確認是 cgroup OOM 還是全域 OOM; (2) 區分"應用記憶體洩漏 (Go goroutine leak / Java heap+off-heap 超標)"與"JVM/Go Runtime 誤讀宿主人總記憶體"或"大流量瞬時緩衝區暴衝 (例如一次讀取大檔案進記憶體)"; (3) 對 Go 服務檢查 `GOMEMLIMIT`, 對 Java 檢查 `-XX:MaxRAMPercentage` 與 Native/Direct Memory, 並抓 `pprof` heap profile 驗證.
- **Evaluation Rubric**:
  - `Pass`: 區分容器 cgroup limit 與 Node 總記憶體.
  - `Strong Hire`: 補充 Runtime 記憶體感知問題 (`GOMEMLIMIT` / JVM container awareness) 與實際 heap/goroutine profiling 驗證手段.
  - `Red Flag`: 以為是 Node 壞掉, 或把 `limits.memory` 無腦調大 10 倍而不查洩漏.

### Q4 [Mid] 微服務搬上 Kubernetes 後, 呼叫外部支付 API 平均每幾千次就會出現一次恰好 `5 秒` 的超時延遲, 原因通常為何? 怎麼修?
- **Model Answer**: 經典 K8s 雙重陷阱: (1) **`ndots:5` DNS 放大**: Pod 預設 `search` 清單加上 `ndots:5`, 查外部網域會觸發多次無效 A/AAAA 查詢; (2) **Linux Kernel `conntrack` UDP Race Condition**: 併發同時送出 A 與 AAAA 兩個 UDP DNS 封包走同一個 source port 做 SNAT 時, 舊版核心 conntrack 表插槽競爭會丟棄其中一個封包, 導致 DNS client 等待預設 `5 秒` 超時後才重試. 解法: 短期在外部網域後加 `.` 或設 `dnsConfig: ndots: "2"`, 並開啟 `single-request-reopen`; 中長期在叢集部署 **NodeLocal DNSCache** (走本地 TCP 到上游 DNS, 徹底繞開 conntrack UDP 競爭).
- **Evaluation Rubric**:
  - `Pass`: 知道 K8s DNS 解析與 `ndots:5` 問題.
  - `Strong Hire`: 精準解釋為什麼恰好是 `5 秒` (`conntrack` A/AAAA race + DNS default timeout) 並給出 `NodeLocal DNSCache` 根治解.
  - `Red Flag`: 只把應用 HTTP timeout 從 3 秒改大成 10 秒.

### Q5 [Mid] 多人協作 Terraform 時, 同事直接去 AWS Console 改了 Security Group, 另外兩個人同時跑 `terraform apply`, 會發生什麼事? 如何防止?
- **Model Answer**: (1) 兩人同時跑 apply 若沒有 **State Locking** (如 S3 + DynamoDB Lock 或 Terraform Cloud), 會造成 State 競爭覆寫 (Lost Update), 導致重複建出資源或 state 與雲端真實狀態徹底脫鉤; (2) 同事手動改 Console 產生 **Configuration Drift**, 下次 `terraform apply` 會依程式碼覆蓋回舊設定而意外斷網. 防護機制: 強制遠端 State + Lock; 關閉生產環境人工寫入 Console 的 IAM 權限 (Read-Only, Break-glass 才給臨時寫權); 所有變更必須經 Git PR -> 自動觸發 CI `terraform plan` 審查 -> 合併後由機器帳號 `apply`, 並設定每日定期 Drift Detection 告警.
- **Evaluation Rubric**:
  - `Pass`: 提到 Remote State Locking 與禁止手動改 Console.
  - `Strong Hire`: 結合 IAM 最小權限, GitOps PR Plan/Apply 工作流與定期 Drift Detection 形成閉環治理.
  - `Red Flag`: 認為"大家口頭在 Slack 喊一聲再跑 apply 就好".

### Q6 [Senior] 如何評估 Kubernetes CNI 選擇 (`iptables` kube-proxy vs. `IPVS` vs. `Cilium eBPF`), 什麼規模下需要遷移?
- **Model Answer**: `iptables` 在每次 Service 變動時需全量重載規則且封包走 $O(N)$ 鏈式比對, 當叢集超過 ~2,000-5,000 個 Services 或 Pod 頻密擴縮時, `kube-proxy` 同步延遲與軟中斷消耗明顯惡化. `IPVS` 解決了 $O(1)$ 查表但仍依賴 Netfilter/conntrack. **Cilium eBPF** 在 socket 層直接做 Service 負載均衡 (Socket-level LB), 跳過 `iptables` 與多層協定棧拷貝, 同時提供 Hubble L3-L7 流程可觀測性與更高效的 NetworkPolicy. 遷移決策必須評估風險: eBPF 對 Linux Kernel 版本有硬性要求 (建議 5.10+ / 5.15+), 需驗證與現有安全 Agent 或舊版節點映像相容性, 採新建節點池逐步切流而非原地直接替換生產叢集 CNI.
- **Evaluation Rubric**:
  - `Pass`: 能比較三者的時間複雜度與效能差異.
  - `Strong Hire`: 點出 Kernel 版本限制, Socket-level LB 原理以及"建新池灰階遷移"的零停機落地路徑.
  - `Red Flag`: 不管叢集只有 20 個 Pod 就喊著要全面上 eBPF + Service Mesh.

### Q7 [Senior] 設計一個高吞吐核心資料層的 Multi-Region 高可用與容災方案 (`RPO = 0` vs `RTO`), 你如何處理跨區延遲與故障切換?
- **Model Answer**: 跨洲 RTT (`100-200 ms`) 物理極限決定了**不可**做跨洲同步強一致寫入, 否則吞吐與延遲都會崩盤. 正確拓撲是"**按業務/用戶屬地切分 Home Region (Cell-Based / Sharded Active-Active)**": 單一寫入請求只路由到該用戶的 Home Region; 在 Home Region 內採跨 AZ 半同步複製/Raft 多數決保證單區 AZ 故障時 `RPO = 0`; 跨洲之間採非同步複製與最終一致性 (Outbox / CDC) 承接災難備援 (`RPO` 數秒至分鐘級). 故障切換不可依賴全自動跨洲盲切 (容易因網路閃斷引發 Split-Brain 腦裂與雙寫衝突), 應採"自動隔離本地壞 AZ + 有明確 Fencing Token / 健康閘門的跨區切換決策".
- **Evaluation Rubric**:
  - `Pass`: 區分同城跨 AZ 同步與跨洲非同步, 理解 `RPO` 與 `RTO` 權衡.
  - `Strong Hire`: 主動提出 Split-Brain 腦裂風險與 Fencing Token, 並用 Home Region / Cell 隔離解決跨區鎖問題.
  - `Red Flag`: 宣稱"用跨洲分散式強一致事務就能同時做到 global RPO=0 且延遲 < 5ms".

### Q8 [Senior] 某團隊把 `user_id` 放進 Prometheus Metric Label 導致監控系統 OOM 崩潰, 另外半夜常被瞬時毛刺告警吵醒. 你如何徹底重構該團隊的可觀測性?
- **Model Answer**: 第一步先止血並治理 **Cardinality Explosion**: 在 OTel Collector 或 Prometheus `metric_relabel_configs` 強制剔除高基數標籤 (`user_id`, `trace_id`, 原始路徑換為路由模板 `/users/:id`), 將用戶維度明細下沉至 Loki 日誌與 Tempo 採樣追蹤 (採 Tail-based sampling 僅全量保留錯誤與高延遲 Trace). 第二步重構告警: 淘汰 CPU/單次錯誤數閥值告警, 全面替換為 **Multi-Window, Multi-Burn-Rate SLO 告警** (例如 `1h/5m` 雙窗口 `14.4x` 急燃燒才觸發 Page 叫醒, `6h/30m` `6x` 慢燃燒轉 Ticket), 讓半夜呼叫精準對應真實用戶損害.
- **Evaluation Rubric**:
  - `Pass`: 指出 `user_id` 高基數問題並提出用 SLO 取代閾值告警.
  - `Strong Hire`: 明確區分 Metrics / Logs / Traces 的資料落點分工, 並完整寫出雙窗口 Burn-Rate 防毛刺邏輯.
  - `Red Flag`: 建議"給 Prometheus 主機加到 1TB RAM 就能撐住 `user_id` label".

### Q9 [Staff] 怎麼推動公司級 Internal Developer Platform (IDP) Golden Paths, 讓 10 個產品團隊"自願採用"而非覺得你在製造官僚障礙?
- **Model Answer**: 平台失敗的最大主因是"強制要求各團隊照規格改寫, 卻沒有幫他們省下時間". 成功推動三步驟: (1) **先找 1-2 個痛點最痛的 Lighthouse Team 共創**, 解決他們最煩的事 (例如新服務從申請 DB, 權限, CI/CD, 監控儀表板原本要 2 週開工單, 用 Golden Path 縮短到 15 分鐘 PR 自助生成); (2) **Built-in Compliance & Observability**: 只要走 Golden Path 就自動附贈符合安全合規與 SLO 看板的基礎設施, 不走就得自己寫冗長的 Production Readiness Review 證明安全; (3) **保留 Escape Hatch**, 允許進階團隊退回底層 Terraform/Helm 自訂, 再將優秀的自訂模式反哺進 Golden Path, 衡量指標為"自然採用率"與"DORA Lead Time".
- **Evaluation Rubric**:
  - `Pass`: 提到減少開發者摩擦與先從試點團隊做起.
  - `Strong Hire`: 闡述"讓合規成為默認副產品", "不靠行政命令靠體驗贏得採用"及"Escape Hatch 機制".
  - `Red Flag`: 回答"寫一份規定要求不走新平台就不准上線".

### Q10 [Staff] 你只有增加 `50%` 的機房/資源預算, 但業務要求系統必須驗證能扛住 `2x` 單 DC 峰值流量 (參考真實大容量壓測挑戰), 你如何做容量規劃與壓測?
- **Model Answer**: 若資源不能等比例擴成 2 倍, 靠硬撐機器行不通, 必須靠**架構瘦身 + 精準壓測 + 優雅降級**把資源效率拉高: (1) 建立服務與資料層資源模型, 找出真正的瓶頸點 (往往不是所有微服務都缺資源, 而是某幾個熱點 DB 分片, Redis 大 Key 或序列化消耗); (2) **Shadow Traffic / 階梯壓測**: 在控制好爆炸半徑的生產隔離或全真壓測環境逐步拉高流量, 量測各層飽和拐點 (Knee of the curve); (3) **優化熱點與消滅冗餘寫入** (如合併批次寫入, 優化索引, 調整快取命中率與連線池複用, 讓單機吞吐提升 30-40%); (4) **定義 2x 流量下的降級矩陣 (Load Shedding & Degradation)**: 非核心功能 (如推薦, 非即時報表, 次要日誌) 在過載時優先卸載, 把 100% 算力留給核心交易/寫入鏈路.
- **Evaluation Rubric**:
  - `Pass`: 知道要找瓶頸點並對非核心功能做降級限流.
  - `Strong Hire`: 結合飽和曲線量測, 針對瓶頸資源定向擴容 (而非全面擴 50%) 與 Load Shedding 保護核心鏈路.
  - `Red Flag`: 回答"不可能, 2x 流量一定要 2x 機器, 叫財務撥預算".

### Q11 [Staff] 一套正在生產環境跑著的跨區關鍵資料平台要執行混沌工程 (Chaos Engineering), 如何避免演習變成真實 P0 生產事故?
- **Model Answer**: 混沌工程的核心是"**驗證已知的韌性假設, 而非盲目在生產環境拔插頭**". 嚴格執行 5 道安全門檻: (1) 先在 Staging/GameDay 環境驗證過故障恢復邏輯正常; (2) 明確定義 **Steady-State (穩態指標)** 與 **Stop Conditions (自動熔斷條件, 如錯誤率一超過 0.5% 自動中止實驗)**; (3) **嚴格縮小 Blast Radius**: 先從單一非關鍵節點, 單一 canary shard 或單一測試用戶群 (Synthetic Traffic) 注入故障; (4) 在低峰時段且所有核心角色 (IC + Domain Owner) 在線 Standby 時執行; (5) 事後將發現的靜默缺陷轉為自動化回歸測試.
- **Evaluation Rubric**:
  - `Pass`: 提到先在測試環境做與控制影響範圍.
  - `Strong Hire`: 給出完整的 Steady-State Hypothesis + 自動 Stop Condition + Canary/Synthetic Blast Radius 控制流程.
  - `Red Flag`: 認為混沌工程就是隨時隨機在生產環境關掉一個 Region 看會不會掛.

### Q12 [Principal / EM] 雲端帳單一年暴漲 80%, 檢查發現大量跨 AZ 流量費與長期高配閒置 K8s 節點, 同時某團隊提議自建 Kafka 取代 Confluent Cloud 省錢. 你如何做 FinOps 與 Build vs. Buy 決策?
- **Model Answer**: 分兩條線處理: (1) **立即 FinOps 止血 (零架構風險)**: 針對跨 AZ 流量啟用 K8s Topology Aware Routing 與 VPC Endpoint, 可快速砍掉 20-30% 網路費; 導入 Karpenter / VPA Right-Sizing 並針對穩態節點簽 Savings Plans; 推行 Showback 讓各業務線看見單位成本 (`Cost / 1M Req`). (2) **Build vs. Buy 3 年 TCO 評估**: 自建 Kafka 不能只看雲端月費省了 $20k/月, 要算入 **至少 2-3 名 Senior SRE/Infra 工程師的年薪機會成本 + 24/7 On-call 負擔 + 升級/容災開發風險**. 若目前業務還在快速擴張期且現有團隊人手吃緊, 先與供應商談 Commit 折扣並優化資料壓縮與保留天數往往 ROI 更高; 只有當規模跨過臨界點 (例如資料團隊已有專職人力且年帳單達百萬美金級別) 才啟動自建遷移.
- **Evaluation Rubric**:
  - `Pass`: 知道看跨 AZ 費用, 並算入人力維護成本來評估自建 Kafka.
  - `Strong Hire`: 完整給出"先技術降本/談商業折扣 -> 再算 3 年人年 TCO 與機會成本"的 Principal 級決策順序.
  - `Red Flag`: 只比較軟體授權費 ($0 vs $20k), 忽略隱性工程人力與 On-call 成本.

### Q13 [Principal / EM] 某核心產品線這個月發生 2 次重大停機, Error Budget 已經透支為負, 但 Product VP 堅持下週雙十一大促功能必須如期上線. 身為 EM/Principal 你怎麼談判與處理?
- **Model Answer**: 不可用情緒對抗或只回一句"依規定全面凍結", 因為高層真正關心的是**商業風險與可選方案**. 步驟: (1) **用客觀事實對齊風險**: 展示過去兩次事故與變更的關聯性 (若不加固, 大促流量進來可能直接全站癱瘓, 損失遠大於延遲單一功能); (2) **提出分級替代方案 (Options with Trade-offs)** 而非只有 Yes/No: 例如將新功能與核心交易路徑做 **Feature Flag 與降級隔離**, 若新功能異常可 10 秒一鍵關閉而不傷主站; 且要求該團隊先把導致前兩次事故的 P0 防呆補齊, 通過加嚴版 PRR 才放行大促功能; (3) **若 VP 仍堅持承擔風險**: 書面記錄風險簽核 (Explicit Risk Acceptance), 同時推動該團隊工程師加入大促值班與回滾演練, 讓權責對等.
- **Evaluation Rubric**:
  - `Pass`: 懂得保護系統穩定性並與產品協商折衷方案.
  - `Strong Hire`: 把二元對立轉化為"風險量化 + 隔離降級選項 + 權責對等簽核", 展現高階主管級溝通成熟度.
  - `Red Flag`: 要嘛無條件投降讓不穩定系統裸奔上線, 要嘛死守教條拒絕溝通造成業務錯過大促視窗.

### Q14 [Director] 當公司工程師從 80 人擴張到 300 人, 原本的單一"Infra Team"天天被各產品線需求淹沒, 延遲交付又頻繁救火. 你如何重新設計組織拓撲, 並向 CFO/CTO 交代預算與成果?
- **Model Answer**: 這是典型的組織成長瓶頸 — 單一團隊同時扛"平台建設", "日常工單"與"全公司救火"必然崩潰. 組織重組三步走: (1) **依 Team Topologies 切分邊界**: 拆為 **Platform Team** (視內部開發者為客戶, 專注 Golden Paths/IDP 與自助化, 消滅人工工單) + **Core Infra Team** (專注 K8s 底座, 網路, 雲/機房與算力效率) + **SRE / Reliability** (定義 SLO/Error Budget, 僅對 Tier-0 核心服務採 Embedded SRE 短期賦能, 而非替產品團隊無限期擦屁股); (2) **建立清晰 On-call 歸屬**: "You build it, you run it"由產品團隊承擔一線業務告警, Platform/SRE 只負責平台底座與工具賦能; (3) **向高層匯報的指標轉譯**: 不講"我們升級了 K8s 1.30", 而是匯報 **DORA Lead Time 縮短 X%, Toil 工單下降 Y%, 單位請求成本 (Cost/Tx) 下降 Z%**, 並結合 CAPEX/OPEX 結構說明未來 12 個月算力 ROI.
- **Evaluation Rubric**:
  - `Pass`: 知道要把 Platform 與 SRE/業務一線維運拆開, 推行 You build it, you run it.
  - `Strong Hire`: 提出清晰邊界設計 + 防止 SRE 變永久保母的 Embedded 退場機制 + 面向 CEO/CFO 的商業指標翻譯.
  - `Red Flag`: 解決方法只有"申請再多招 20 個維運工程師來接工單".

### Q15 [Grill-Me · Resume 錨點] 你在 ByteDance 將"一次性合規遷移專案"演進為統一的跨 DC 備援與 Data SDLC 平台並降低 2 個職等維護成本; 若今天面試官質疑"你沒有 50 人直屬匯報線, 憑什麼認為這算 Staff+ 跨組織能力?", 你如何嚴謹回答並守住誠實邊界?
- **Model Answer**: 嚴格區分"職權管理 (People Management)"與"技術影響力 (Technical Leverage)": (1) **誠實界定邊界**: 直接明確說明在 ByteDance 並無幾十人的行政匯報線 (唯一正式帶 5 人管理經驗在 Change Healthcare), 當時是透過架構說服與平台產品化推動採用; (2) **還原高不確定性與跨部門摩擦**: 起初因合規死線逼近, 各業務線各自建置一次性跨區資料通道, 長期下去每個服務都得由 Senior 級工程師手動維護對帳與容錯. 我先承認短期妥協的必要性, 再設計統一傳輸骨幹與 Data SDLC 規範 (residency, retention, 跨區備援), 讓新業務與非錢包團隊只需呼叫抽象層即可滿足合規與跨 DC 容錯, 實質把原本高職等才能處理的複雜度降維 2 個職等; (3) **可驗證結果**: 影響力是由"其他業務線自願採用該框架"以及"在 `5M QPS` / `99.99% SLO` 下僅擴 `50%` 容量扛住 `2x` 壓測"的真實生產數據證明的.
- **Evaluation Rubric**:
  - `Pass`: 不誇大管理人數, 能講出將一次性解法收斂為共用平台的動機與價值.
  - `Strong Hire`: 誠實劃清 People Management 與 Technical Leadership 邊界, 完整呈現"短期妥協 -> 抽象收斂 -> 跨業務線自願採用 -> 量化指標驗證"的 Staff+ 敘事弧線.
  - `Red Flag`: 含糊其詞暗示自己在 ByteDance 管了幾十人, 或只講技術細節卻講不出為何其他團隊願意採用.
