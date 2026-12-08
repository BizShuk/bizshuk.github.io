# HFT & High-Availability Trading Systems Career Roadmap

以 [Resume.md](../../resume/Resume.md) 與 [JD Library](../../resume/jd/README.md) 為事實基準, 規劃從現有「高併發錢包 / 分散式資料層 / Go + Java」履歷切入 **HFT 量化交易與交易所交易系統** 的分階段路線圖.

- [互動式網頁版 (index.html)](index.html)
- [完整架構實戰與 Grill-Me 指南 (guide.md)](guide.md)

---

## 1. 履歷起點與誠實邊界 (Baseline & Honest Boundaries)

> 依據 [jd_role_map.md](../../resume/docs/tutorials/jd_role_map.md): `low_latency_trading` 與 `payments` / `cloud_platform` 在領域上`不相鄰`, 核心低延遲撮合無法靠單一 side project 直接跳級, 正確入口是「`高可用分散式交易系統 (Track B)` + `量化公司基礎設施 / 平台 / SRE / Java Platform`」, 再向 `超低延遲核心 (Track A)` 延伸.

### 1.1 可直接兌現的優勢 (Direct Leverage from Resume.md)

| 履歷事實 | 對應交易系統價值 | 目標軌道 |
| --- | --- | --- |
| ByteDance 錢包資料層 (~`5M QPS` 全球 / ~`2M QPS` 單 DC / `99.99%` SLO / `2x` 壓測) | 高可用、容錯、背壓、熱點分片 (`user_id` / `order_id`) 與跨資料中心資料備援 | Track B & Quant SRE / Platform |
| 錢包對帳與交易一致性 + 跨區合規資料 SDLC | 三方自動化對帳、CAS 狀態機、Outbox 冪等性、多區域一致性取捨 | Track B (OKX / Binance / 交易平台) |
| Go (`Kitex/gRPC`) + Java (`Spring Boot / Batch / Data` ~4.5 年) | 雙語切換能力: Go 快速寫無指標值切片工具 / 高併發服務; Java 承接企業平台與 Off-Heap 演化 | Track B & Java Trading Platform |
| Change Healthcare 共用框架 (EventBus, Secret Manager, Lambda) + 5 人 Tech Lead | 跨團隊平台抽象能力、Code Review 標準、RFC 設計與 ~100 場面試經驗 | Staff IC / Lead / Platform |
| TSMC MLOps GPU 排程器 + AI Agent SDK | 量化研究算力排程 (`Distributed Compute`)、AI 工具接入與開發者平台 | Quant Research Infra / Applied AI |

### 1.2 誠實邊界 (Do Not Claim)

以下項目嚴格依 [competency_multiyear_roadmap.md](../../resume/docs/interview/competency_multiyear_roadmap.md) 與各 JD 缺口分析遵守:

- **不可宣稱有真實生產環境低延遲撮合引擎 / HFT 交易策略經驗**: 過去是「高流量錢包與支付資料層」, 面試時以機制類比, 不冒充交易經驗.
- **不可宣稱專家級 Linux 核心 / 硬體網卡 (Solarflare / DPDK / FPGA) 生產實戰**: 目前屬於應用層與分散式系統, Kernel Bypass 與 OS 調校屬於 Phase 2–3 學習驗證項目.
- **不可宣稱 C++ / OCaml / kdb+q 生產主力**: 履歷中的 C++ 僅限演算法刷題 (`LeetCode`), Python 為腳本與功能測試工具.
- **管理幅度誠實揭露**: 直接帶人規模為 `5` 人 (Change Healthcare), ByteDance 的跨團隊影響力來自「平台框架與資料 SDLC 採用」而非匯報線.

---

## 2. 雙軌定位與職缺矩陣 (Two-Track Positioning & JD Matrix)

結合 [guide.md](guide.md) 的 Track A / Track B 劃分與 [pkg/resume/jd/](../../resume/jd/) 現有新加坡職缺評分:

### Track B + 交易平台橋接 (立即可投 · Score 70–84)

這批職缺考驗 `高可用分散式系統`, `資金一致性`, `狀態機冪等`, `平台抽象` 與 `大規模生產事故排障`, 是目前投資報酬率最高的切入點:

| 分數 | 公司 | 職缺 | 角色/分軌 | 核心對位與主要缺口 | JD 檔 |
| ---: | --- | --- | --- | --- | --- |
| `84` | OKX | Senior Staff Engineer, Payment | `staff_ic` / `payments` | 錢包資料層、對帳、5M QPS 直接對位; 補加密支付領域語彙 | [查看](../../resume/jd/okx/senior_staff_engineer.payment.md) |
| `82` | Balyasny | Macro Software Engineer | `ic` / `business` | Go/Java + 關聯式 DB + AI Agent API; 缺 FICC 與市場資料 | [查看](../../resume/jd/balyasny/macro_software_engineer.macro_technology.md) |
| `80` | Citadel | Site Reliability Engineer | `ic` / `infra` | 大規模容量規劃、跨區遷移、根因診斷; 缺交易桌支援與網路底層 | [查看](../../resume/jd/citadel/site_reliability_engineer.engineering.md) |
| `80` | OKX | Staff/Senior Java Engineer, OKX Web3 Wallet | `ic` / `crypto` | Java + 錢包一致性 + 高可用; 補 Web3 鏈上模型 | [查看](../../resume/jd/okx/staff_senior_java_engineer.okx_web3_wallet.md) |
| `78` | Binance | Backend Engineer (Java) - Trading | `ic` / `crypto` | Java + 高併發交易後端與一致性; 補現貨/合約領域語彙 | [查看](../../resume/jd/binance/backend_engineer.java_trading.md) |
| `76` | OKX | Senior/Staff Engineer, P2P Trading | `ic` / `crypto` | Java/Go 雙語、狀態機、防超賣與冪等; 缺 ES 與 P2P 法幣風控 | [查看](../../resume/jd/okx/senior_staff_engineer.p2p_trading.md) |
| `76` | Citadel Securities | Site Reliability Engineer | `ic` / `infra` | `low_latency_trading` SRE 入口: 容量規劃、遷移、根因; 缺 OS/TCP-UDP 調校 | [查看](../../resume/jd/citadel_securities/site_reliability_engineer.engineering.md) |
| `74` | Headlands | Java Software Developer | `ic` / `business` | 優秀 Java、分散式儲存、90%+ 測試; 缺交易業與 C++ 加分項 | [查看](../../resume/jd/headlands/java_software_developer.platform.md) |
| `74` | Jane Street | Production Engineer | `ic` / `infra` | 冷靜處理重大事故、監控與工具建置; OCaml 可入職後學 | [查看](../../resume/jd/jane_street/production_engineer.software_engineering.md) |
| `74` | HRT | Software Engineer - Python | `ic` / `business` | 交易技術周邊自動化/工具/資料流; 需強化 Python 工程敘事 | [查看](../../resume/jd/hudson_river_trading/software_engineer_python.trading_tech.md) |
| `72` | Citadel Securities | Trading Platform Software Engineer | `ic` / `business` | APAC 交易桌工具與資料平台; 缺金融概念 (`PnL/Risk`) 與 `kdb+/q` | [查看](../../resume/jd/citadel_securities/trading_platform_software_engineer.trader_platform.md) |
| `72` | Jump Trading | Cloud Systems Engineer | `ic` / `infra` | Cloud/K8s/Terraform/CI-CD 與分散式自動化 | [查看](../../resume/jd/jump_trading/cloud_systems_engineer.production_engineering.md) |
| `70` | Squarepoint | Software Developer - Data Reliability | `ic` / `infra` | 資料管線可靠性與監控 | [查看](../../resume/jd/squarepoint_capital/software_developer.data_reliability.md) |

> 註: 目前進行中的 `OKX Phone Screen` (Trading Services team, Go/Java/C++/Rust 任一為主力, 3 輪) 正好落在 Track B 與交易系統交界處, 見 [pkg/resume/jd/README.md](../../resume/jd/README.md).

### Track A 核心低延遲橋接目標 (中長期累積 · Score 35–68)

| 分數 | 公司 | 職缺 | 主要門檻缺口 (需靠 Phase 2–3 補課或先入 Quant 內轉) | JD 檔 |
| ---: | --- | --- | --- | --- |
| `68` | DRW | Senior SWE, Trading Team (Mid-Freq) | 中頻權益類交易邏輯、低延遲系統實戰 | [查看](../../resume/jd/drw/senior_software_engineer_trading_team.equity_midfreq.md) |
| `65` | Tower Research | Trading Systems Reliability Engineer | 交易系統底層排障與網路協定實務 | [查看](../../resume/jd/tower_research/trading_systems_reliability_engineer.quantitative_trading.md) |
| `64` | HRT | SWE - Distributed Compute | 大規模計算集群排程 (可銜接 TSMC GPU 排程經驗) | [查看](../../resume/jd/hudson_river_trading/software_engineer_distributed_compute.trading_tech.md) |
| `60` | Citadel Securities | Quantitative Developer / Research Eng | 量化研究管線、C++ / 高效能 Python | [查看](../../resume/jd/citadel_securities/quantitative_developer_research_engineer.engineering.md) |
| `58` | Headlands | C++ Software Developer | 現代 C++ 低延遲實戰 | [查看](../../resume/jd/headlands/cpp_software_developer.platform.md) |
| `55` | HRT | Trading Systems Engineer | 硬體/網路/核心級 Linux 專家與 SaltStack | [查看](../../resume/jd/hudson_river_trading/trading_systems_engineer.trading_tech.md) |
| `55` | Optiver | C++ Software Engineer | 現代 C++、做市商低延遲系統 | [查看](../../resume/jd/optiver/c_plus_plus_software_engineer.commodities_technology.md) |
| `35` | OKX | Staff/Senior Staff SWE, Matching Engine | 低延遲撮合引擎實戰、組合語言除錯 | [查看](../../resume/jd/okx/staff_senior_staff_software_engineer.matching_engine.md) |

---

## 技能樹總覽 (Skill Tree Diagram)

```mermaid
flowchart TD
  subgraph B0["Baseline (Resume.md 起點)"]
    B_GO["Go Kitex/gRPC + Java Spring (~5M QPS / 99.99% SLO)"]
    B_LEDGER["Wallet Reconciliation + Data SDLC + Shared Frameworks"]
  end

  subgraph P0["Phase 0 (1-2W): Track B 高可用分散式交易"]
    P0_HA["Multi-Region Home-Region Sharding + T+0/T+1 三方對帳"]
    P0_SM["CAS 狀態機 + Transactional Outbox + Redis Lua 預扣"]
    P0_GRILL["OKX P2P 隔離架構與 12 題 Grill-Me 敘事"]
  end

  subgraph P1["Phase 1 (2-4W): Quant Platform / SRE 橋接"]
    P1_FIX["FIX 4.2/4.4 Session vs SBE / OUCH / ITCH"]
    P1_OB["L2/L3 Order Book, Collar, Queue Priority 與 SOR"]
    P1_UDP["Multicast UDP 丟包診斷與 4 層 Gap Fill"]
  end

  subgraph P2["Phase 2 (4-8W): Zero-GC 與確定性底層"]
    P2_MEM["Java Off-Heap (Epsilon/Agrona) vs Go noscan / SoA"]
    P2_RING["無鎖 SPSC Ring Buffer (64B Cacheline Padding)"]
    P2_L3["單執行緒 L3 Limit Order Book (O(1) 撤單)"]
  end

  subgraph P3["Phase 3 (長期): Core HFT 與硬體加速"]
    P3_OS["Linux Kernel Tuning (isolcpus / NUMA / HugePages)"]
    P3_BYPASS["Kernel Bypass (OpenOnload / ef_vi / DPDK / RDMA)"]
    P3_CPP["Modern C++20 Atomics + FPGA PCIe DMA 協作"]
  end

  B_GO --> P0_HA
  B_LEDGER --> P0_SM
  B_LEDGER --> P0_GRILL
  P0_HA --> P1_UDP
  P0_SM --> P1_FIX
  P0_SM --> P1_OB
  P1_FIX --> P2_RING
  P1_OB --> P2_L3
  P1_UDP --> P2_MEM
  P2_MEM --> P2_RING
  P2_RING --> P2_L3
  P2_MEM --> P3_OS
  P2_RING --> P3_BYPASS
  P2_L3 --> P3_CPP
```

---

## 3. 四階段轉軌行動路線 (Phase 0 – Phase 3)

### Phase 0: 立即備戰 Track B 與現有面試 (1–2 週)

`目標`: 打通 OKX Trading Services / P2P / Payment 與交易所後端面試, 並將 ByteDance 錢包經歷轉化為無懈可擊的 Staff 級系統設計敘事.

- [ ] 精熟 [guide.md §3](guide.md#3-track-b高可用分散式交易與-okx-p2p-隔離架構): 多區域分片雙活 (`fiat_currency` Home Region)、`T+0` 流式 + `T+1` 批次三方對帳、`RELEASING` 未知態補償邊界.
- [ ] 手寫並能白板推導 `CAS + Transactional Outbox` (Java Spring Boot) 與 `Redis Lua 預扣 + SQL 樂觀鎖` (Go).
- [ ] 完成 [guide.md §5](guide.md#5-過去經驗grill-me自我深挖實戰題庫) 12 題 Grill-Me 與 [competency_multiyear_roadmap.md](../../resume/docs/interview/competency_multiyear_roadmap.md) 第 5 節一致性深挖題 (明確區分實際做過的與機制推演).

### Phase 1: 量化公司平台 / SRE / Java 開發橋接 (2–4 週)

`目標`: 補足 Quant Firm (Citadel / Citadel Securities / Jane Street / Headlands / Balyasny) 在交易常識, 網路協定與可觀測性的語言對齊.

- [ ] 掌握 `FIX Protocol (4.2/4.4)` Session Layer (`35=0/2/4/8`, `150=ExecType`, `39=OrdStatus`, `11=ClOrdID` / `41=OrigClOrdID`) 與二進位協定 (`SBE / OUCH / ITCH`) 的設計差異 ([guide.md §2.7](guide.md#27-金融通訊協定fix-protocol-vs-sbe--ouch--itch)).
- [ ] 掌握 `L2/L3 Order Book`, `Marketable Limit Collar`, `Queue Priority` 與 `SOR Overfill Protection` 基礎語彙 ([guide.md §2.4–2.6](guide.md#24-核心撮合引擎matching-engine與-l2l3-order-book)).
- [ ] 針對 SRE / Production Engineer 軌道補齊 `TCP/IP vs Multicast UDP` 丟包診斷、`SO_RCVBUF` 溢位與非阻塞 4 層 Gap Fill 模型 ([guide.md §2.5](guide.md#25-行情處理系統market-data-feed-handler與非阻塞-gap-fill)).

### Phase 2: Zero-GC Java 與確定性低延遲基礎工程 (4–8 週)

`目標`: 以工程實作與基準測試數據建立 Track A 可信度, 支撐 Headlands Java Platform 與中頻交易開發面試.

- [ ] 實作並壓測 `Off-Heap SPSC Ring Buffer` (`VarHandle` `getAcquire`/`setRelease` + Cacheline 64B Padding) 與 Go `noscan` `SpscRingBuffer` ([guide.md §2.3](guide.md#23-無鎖-spsc-ring-buffer-實作對照java-vs-go)).
- [ ] 驗證標準: Java 端透過 `JMH -prof gc` 測得 `0 B/op` 與 `JOL` 檢查 64B 邊界; Go 端透過 `go build -gcflags="-m=2"` 與 `go test -benchmem` 驗證 `0 allocs/op`.
- [ ] 實作單執行緒 `L3 Limit Order Book` 原型: `Long2LongHashMap` (開放定址) + Off-Heap Slab / Go SoA 陣列 + 侵入式雙向鏈結串列達成 $O(1)$ 撤單.

### Phase 3: Linux 核心調優、Kernel Bypass 與 C++20 延伸 (長期)

`目標`: 若通過 Quant Platform / SRE 進入產業, 或計畫直接挑戰一線 Core HFT C++ / Trading Systems 職缺, 補齊硬體與 OS 邊界.

- [ ] 掌握 Linux 確定性調優參數與量測: `isolcpus` / `nohz_full` / `rcu_nocbs`、`numactl`、關閉 HT 與 C-states (`max_cstate=0`)、`1G HugePages`、`ethtool -C rx-usecs 0` ([guide.md §2.8](guide.md#28-linux-核心網路與硬體加速調優)).
- [ ] 理解 User-Space Network (`OpenOnload` / `ef_vi` / `DPDK` / `RoCEv2 RDMA`) 與 FPGA PCIe BAR + DMA Ring Buffer 分工模型.
- [ ] 將既有的 C++ 演算法基礎延伸至 Modern C++20 (`std::atomic` memory ordering, `constexpr`, cache-friendly data structures).
