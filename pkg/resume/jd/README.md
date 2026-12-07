# 職缺庫 (Job Description Library)

`tech lead / architect / engineering manager / team scaling` 方向的職缺蒐集與匹配度評估,
以新加坡為主, 另收錄台灣 TSMC 一批 (見 `台灣職缺的地點前提`).
每份 JD 皆含 `原始連結`, `完整任職要求`, `匹配度評分 (0-100)` 與 `薪酬 (若公開)`.

`怎麼讀這個庫`: 術語, 角色軌道判別與角色地圖畫法見
[docs/tutorials/jd_role_map.md](../docs/tutorials/jd_role_map.md)

`常用入口`: [Amazon Career Dashboard (Applicant)](https://account.amazon.jobs/en-US/applicant) · [Apple Career Dashboard](https://jobs.apple.com/app/en-sg/profile/roles) · [Meta Careers (Job Search)](https://www.metacareers.com/jobsearch/) · [Google Careers (Application Dashboard)](https://www.google.com/about/careers/applications/dashboard) · [Visa Careers (Workday Applicant Home)](https://visa.wd5.myworkdayjobs.com/en-US/Visa/userHome) · [JPMorgan Career Dashboard](https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/my-profile)

`最近一次蒐集`: 2026-12-07 · `最近一次狀態盤點`: 2026-12-07 · 共 `315` 檔 · 覆蓋範圍與未涵蓋公司見 [_coverage_notes.md](_coverage_notes.md)

## JD 清單 (Index)

所有 JD 依公司分組或依分數排序, 見 [index.html](index.html) (由 `../scripts/build_jd_index.py` 產生).

`狀態圖示`: ⬜ `not_applied` · ⭐ `shortlisted` · 📤 `applied` · 🔎 `screening` · 🗣️ `interviewing` · 🎉 `offer` · ❌ `rejected` · ↩️ `withdrawn` · 🔒 `closed` (取自各 JD 檔 front matter 的 `status`)

## 投遞追蹤 (Application Tracker)

`status` 欄位的單一事實來源仍是各 JD 檔的 front matter, 本表只列出`不是 not_applied` 的檔案.

| 狀態 | 投遞日 | 分數 | 職缺 | 公司 | 目前階段 | 檔案 |
| :---: | --- | ---: | --- | --- | --- | --- |
| 📤 | 2026-12-04 | `84` | Senior Software Engineer | Apple | `Application` | [檔案](apple/senior_software_engineer.singapore.md) |
| 📤 | 2026-12-04 | `80` | Lead Software Engineer, Backend | Grab | `Application` | [檔案](grab/lead_software_engineer.backend_flip.md) |
| 📤 | 2026-12-04 | `74` | Team Lead - Software Engineer | Adyen | `Application` | [檔案](adyen/team_lead_software_engineer.md) |
| 📤 | 2026-12-04 | `74` | Engineering Manager, Issuing Platform | Airwallex | `Application` | [檔案](airwallex/engineering_manager.issuing_platform.md) |
| 📤 | 2026-09-24 | `84` | Software Development Engineering Manager | Apple | `Application` | [檔案](apple/software_development_engineering_manager.apple_store_online.md) |
| 🔎 | 2026-09-17 | `81` | Senior Software Engineer, AICET (1-year Contract) | NUS | `Screening` | [檔案](nus/senior_software_engineer.aicet.md) |
| 📤 | 2026-09-10 | `52` | Software Engineer, Principal | Meta | `Application` | [檔案](meta/software_engineer_principal.xf_apac_products.md) |

`已知重疊`: Forward Deployed Engineer, Enterprise AI 的 Senior 與 Staff 兩檔已同時投遞.
依`同一份 JD 的多職級版本`一節的判準, 這類情況原則上只投職級高的那一檔;
兩檔並投時需留意 recruiter 可能自行擇一, 且低職級版本會壓低薪酬錨點.

## 獵頭電話篩選 (Headhunter Phone Screens)

### OKX

`記錄日期`: 2026-12-07 · `詳細紀錄與逐字稿`: Gmail label `Work`, 主旨 `OKX Phone Screen` · `聯絡人`: [linkedin.com/in/kiewray](https://www.linkedin.com/in/kiewray/)

- `團隊`: Trading services team
- `技術語言`: Golang / Java / C++ / Rust, 任一種為主力即可 (any major)
- `工作語言`: 中文為主, 英文為輔 (Ch major, En minor)
- `流程`: 共 `3` 輪
    1. 10 分鐘初篩 (round check)
    2. Engineer 面談 (可能因職級多加一輪)
    3. Hiring manager 面談

## 分數的意義 (Scoring Rubric)

分數是 `履歷 (Resume.md) 對 JD 硬性要求的覆蓋率`, 加上軟性要求與領域相鄰度的調整,
`不是` 錄取機率. 對照基準:

| 區間 | 意義 |
| --- | --- |
| `80 以上` | 硬性要求全數達標, 缺口僅在可自學的工具層, 應列為主投 |
| `65 - 79` | 硬性要求達標但有一項領域缺口 (支付, 會計, 加密貨幣等), 值得投, 需準備領域說法 |
| `50 - 64` | 有一項結構性缺口 (客戶面向經驗, 管理幅度), 屬拉伸型, 面試本身有情報價值 |
| `50 以下` | 缺口為職涯類型或核心語言等級, 不建議投遞, 保留作為門檻參照 |

`語言評分 (2026-12-07 修訂)`: 履歷已列的語言完整給分; 通用 Python 要求算命中 (敘事仍只寫腳本與簡單功能測試, 不得寫成生產主力), 高效能或優化 Python 只給 `60%`, 具名函式庫或框架 (pandas / NumPy, `Django`, `FastAPI`, ML 函式庫) 仍是缺口. 履歷未列的語言, 只要 JD 沒設為硬性限制也沒綁定特定領域或用法, 給 `80%` 覆蓋; 只列在加分項同樣 `80%`; 量化或交易公司 (Squarepoint, Jump, Optiver, Citadel, HRT 等) 的加分項 C++ 或 Rust 給 `60%`. `strong` / `expert` / `精通`, 以及語言出現在職稱裡, 都不算硬性限制. 硬性門檻只在有明示年資或數量門檻時成立 (如 `4+ years C++`); 綁定領域或用法 (低延遲 C++, kdb+/q, 具名函式庫或框架) 仍是缺口; Kubernetes 與 Terraform 維持 deploy-only. 只改評分, 不改敘事.


## 台灣職缺的地點前提 (Taiwan Postings)

本庫預設以`新加坡`為工作地點, 因為履歷現況是新加坡 PR 且常駐新加坡.
`tsmc/` 底下的台灣職缺, 以及 2026-12-06 收入的 Google 台灣職缺 (台北 / 板橋), 是例外, 工作地點在`台灣`.

這批的評分`仍然只計算履歷對 JD 硬性要求的覆蓋率`, 不因地點折抵, 以維持與其他檔案的可比性.
實際投遞前必須處理 `搬遷`: 薪酬需以台灣計價, 且涉及放棄新加坡在地累積, 這是分數之外的獨立決策, 寫在各檔的 `我的對位敘事`.
`tsmc/` 各檔另外還有 `再任 (rehire)`: 履歷有 2022 年 3 月至 7 月在 TSMC 任職 5 個月的紀錄 (離職原因為文化契合度,
  主管與部門經理皆給予肯定). 這段一定會被內部系統標記, 應主動說明而非迴避. 這條只適用 TSMC, 不適用 Google 台灣職缺.

## 同一份 JD 的多職級版本 (Duplicate Postings)

Airwallex 的 `Staff / Senior Software Engineer, Billing` 兩檔在 MyCareersFuture 上的
`職務描述本文完全相同 (byte-identical)`, 僅 `薪幅`, `最低年資` 與 `職缺數` 不同.
遇到這類雇主同時掛多職級的情況, 判準是 `投薪幅高的那一檔`:
既然硬性要求一字不差, 低薪版本不會提高錄取機率, 只會壓低起薪錨點.

Meta 的 `Forward Deployed Engineer, Enterprise AI` 兩檔則是另一種形態: `職缺標題字面完全相同`,
但內文分別自述為 `Senior` 與 `Staff`, 年資門檻 (6 年 vs 8 年) 與職責重心 (單案落地 vs 架構與路線圖) 都不同.
這類`非逐字相同`的多職級掛法, 兩檔都要獨立建檔並各自評分: 投遞仍以高職級那一檔為主,
但低職級版本要保留作為`降級 offer 的參照錨點`, 而不是直接視為重複.

Meta 的 `Business Support Engineer` 兩檔 (AdTech 與 Meta Business Agents) 是`同職級不同產品線`,
職責條目幾乎逐字相同, 差別在支援的產品與 AdTech 版多出的領域知識要求, 因此分開建檔但共用同一份缺口分析.

## 缺口分析 (Gap Analysis)

部分職缺另附缺口分析與角色地圖, 說明`缺什麼`, `缺了會怎樣`, `怎麼補`, 以及是否值得轉向.
排序總表中標記 `+缺口分析` 者為`內嵌`於該 JD 檔案的 `缺口分析 (Gap Analysis)` 區塊:

- [archived/google/geo_expansion_lead.google_cloud.md](archived/google/geo_expansion_lead.google_cloud.md) - Google Cloud APAC 資料中心區域損益 (商業策略軌道)
- [grab/lead_software_engineer.backend_flip.md](grab/lead_software_engineer.backend_flip.md) - Grab FLIP 內部開發者平台 Go 深度舉證缺口 (開發者體驗軌道)
- [archived/redhat/ai_specialist_solution_architect.apac_technology_sales.md](archived/redhat/ai_specialist_solution_architect.apac_technology_sales.md) - Red Hat AI SSA 推論服務層缺口 (AI 平台軌道), 補齊教材見 [docs/tutorials/ai_inference_serving.md](../docs/tutorials/ai_inference_serving.md)
- [tsmc/ai_hpc_manager.ai_hpc_platform.md](tsmc/ai_hpc_manager.ai_hpc_platform.md) - TSMC AI HPC 的 HPC 本業技術棧缺口 (MPI, CUDA 與運算層 vs 排程層之別)
- [meta/software_engineer_principal.xf_apac_products.md](meta/software_engineer_principal.xf_apac_products.md) - Meta Principal 的組織級 scope 與產品變現領域缺口 (職級幅度而非軌道)
- [archived/carharbor/technical_lead.web3_marketplace.md](archived/carharbor/technical_lead.web3_marketplace.md) - CarHarbor Web3 車輛市集的 TypeScript 棧與鏈上所有權一致性缺口 (本庫第一條 Web3 / 鏈上軌道, 另含雇主可查證性的盡職調查前提)
- [meta/business_support_engineer.business_agents.md](meta/business_support_engineer.business_agents.md) - Meta 支援工程軌道的 PyTorch 微調與夥伴面向缺口 (本庫第一組 Support Engineering 職缺, AdTech 版共用此結論)
- [meta/director_compliance_assurance.regulatory_compliance_programs.md](meta/director_compliance_assurance.regulatory_compliance_programs.md) - Meta RCP Director 的第二道防線軌道缺口與七年路徑圖 (GRC / Trust & Safety 軌道)
- [meta/ai_data_center_development_manager.data_center_strategy.md](meta/ai_data_center_development_manager.data_center_strategy.md) - Meta 實體資料中心選址開發的不動產與公用事業軌道缺口 (與 Google Geo Expansion Lead 同一條線索的兩個端點), 電力側教材見 [pkg/dc_energy](../../../../pkg/dc_energy/)
- [nus/senior_software_engineer.aicet.md](nus/senior_software_engineer.aicet.md) - NUS AICET 的 Rails 工具缺口與職級錯位 (本庫第一檔大學研究中心 / AI EdTech 軌道, 含 1 年合約的角色價值判斷)
- [archived/anthropic/applied_ai_architect.technical_success.md](archived/anthropic/applied_ai_architect.technical_success.md) - Anthropic Applied AI Architect 的 10+ 年 Pre-Sales 客戶面向架構師與企業採購週期缺口 (AI Lab GTM 客戶面向軌道)
- [google/senior_software_engineer.cloud_aiml_infrastructure.md](google/senior_software_engineer.cloud_aiml_infrastructure.md) - Google Cloud 台北 AI/ML 基礎設施的 3 年端到端 ML 硬性缺口, 以及新加坡搬遷決策 (雲 ML infra 軌道)
- [google/senior_software_engineering_manager.gke_apac.md](google/senior_software_engineering_manager.gke_apac.md) - Google Cloud 台北 GKE APAC 經理職的 Kubernetes 擁有權與 AI/ML 基礎設施年數缺口, 以及搬遷決策 (容器平台管理軌道)
- [google/senior_software_engineer.cloud_networking_interconnect.md](google/senior_software_engineer.cloud_networking_interconnect.md) - Google Cloud Interconnect 的 SDN / BGP 網路控制面領域缺口 (雲網路基礎設施軌道)
- [google/senior_software_engineer.android_trust.md](google/senior_software_engineer.android_trust.md) - Google Android Trust 的 Android 與資安逆向領域缺口 (App 安全分析平台軌道)
- [google/software_engineering_manager.cloud_diagnostics.md](google/software_engineering_manager.cloud_diagnostics.md) - Google Cloud 台北診斷軟體經理職的硬體診斷領域缺口 (最低資格) 與轉經理軌, 搬遷台北
- [google/forward_deployed_engineering_manager.applied_ai.md](google/forward_deployed_engineering_manager.applied_ai.md) - Google Cloud Applied AI FDE 經理的 RAG / 多代理客戶生產舉證與客戶面向職系缺口
- [google/forward_deployed_engineer.generative_ai_mandarin.md](google/forward_deployed_engineer.generative_ai_mandarin.md) - Google Cloud GenAI FDE 的 GCP, RAG 管線與客戶上線舉證缺口 (客戶面向職系, 低於履歷職級)
- [google/technical_solutions_engineer.infrastructure_data_center.md](google/technical_solutions_engineer.infrastructure_data_center.md) - Google Cloud TSE 基礎設施 (資料中心供應鏈軟體棧) 的對外客戶倡議與輪班條件缺口 (技術支援職系)
- [google/technical_solutions_engineer.cloud_billing.md](google/technical_solutions_engineer.cloud_billing.md) - Google Cloud TSE 計費的客戶倡議, 網路封包層與輪班缺口 (技術支援職系)
- [google/customer_solutions_engineer.infrastructure_mandarin.md](google/customer_solutions_engineer.infrastructure_mandarin.md) - Google Cloud CSE 基礎設施的對外客戶專案, GCP 與夜班輪值缺口 (技術支援職系)
- [airwallex/staff_software_engineer.billing_backend.md](airwallex/staff_software_engineer.billing_backend.md) - Airwallex Staff Software Engineer Backend, Billing 的結構性缺口 (見檔內缺口分析), 分數 `58`
- [airwallex/engineering_director.payments_platform.md](airwallex/engineering_director.payments_platform.md) - Airwallex Engineering Director, Payments Platform 的結構性缺口 (見檔內缺口分析), 分數 `52`
- [airwallex/head_of_engineering.payments_platform.md](airwallex/head_of_engineering.payments_platform.md) - Airwallex Head of Engineering, Payments Platform 的結構性缺口 (見檔內缺口分析), 分數 `52`
- [airwallex/senior_data_engineer.knowledge_platform.md](airwallex/senior_data_engineer.knowledge_platform.md) - Airwallex Senior Data Engineer, Knowledge Platform 的結構性缺口 (見檔內缺口分析), 分數 `52`
- [airwallex/senior_data_platform_engineer.knowledge_platform_ai_enablement.md](airwallex/senior_data_platform_engineer.knowledge_platform_ai_enablement.md) - Airwallex Senior Data Platform Engineer, Knowledge Platform & AI Enablement 的結構性缺口 (見檔內缺口分析), 分數 `52`
- [airwallex/senior_software_engineer.ecosystem.md](airwallex/senior_software_engineer.ecosystem.md) - Airwallex Senior Software Engineer, Ecosystem 的結構性缺口 (見檔內缺口分析), 分數 `58`
- [airwallex/software_engineer.ecosystem.md](airwallex/software_engineer.ecosystem.md) - Airwallex Software Engineer, Ecosystem 的結構性缺口 (見檔內缺口分析), 分數 `58`
- [airwallex/senior_ai_engineer.ai.md](airwallex/senior_ai_engineer.ai.md) - Airwallex Senior AI Engineer 的結構性缺口 (見檔內缺口分析), 分數 `62`
- [airwallex/senior_software_engineer.infra_cloud_security.md](airwallex/senior_software_engineer.infra_cloud_security.md) - Airwallex Senior Software Engineer, Infra (Cloud & Security) 的結構性缺口 (見檔內缺口分析), 分數 `56`
- [squarepoint_capital/trading_infrastructure_support_engineer.trade_flow_support.md](squarepoint_capital/trading_infrastructure_support_engineer.trade_flow_support.md) - Squarepoint TIS IC 的四年支援年資與交易網路 (multicast / PTP) 缺口 (交易基礎設施支援軌道)
- [squarepoint_capital/software_developer.risk_reliability.md](squarepoint_capital/software_developer.risk_reliability.md) - Squarepoint Risk Reliability 的 L2 支援舉證與 Risk 領域缺口; 通用 Python 已於 2026-12-06 改為命中 (交易公司可靠性平台軌道)
- [squarepoint_capital/software_developer.data_reliability.md](squarepoint_capital/software_developer.data_reliability.md) - Squarepoint Data Reliability 的金融資料上線缺口; 通用 Python 年資已於 2026-12-06 改為命中 (資料生態系可靠性軌道)
- [squarepoint_capital/software_developer.data_products_and_services.md](squarepoint_capital/software_developer.data_products_and_services.md) - Squarepoint Data Products 的 web / 全端舉證缺口; 通用 Python 已算命中 (資料產品全端軌道)
- [squarepoint_capital/platform_compute_specialist.platform_compute.md](squarepoint_capital/platform_compute_specialist.platform_compute.md) - Squarepoint Platform Compute 的 Linux fleet 與 IaC 擁有權缺口 (交易公司基礎設施軌道)
- [squarepoint_capital/software_developer.internal_compute_frameworks_python.md](squarepoint_capital/software_developer.internal_compute_frameworks_python.md) - Squarepoint ICF 的高效能 Python 部分缺口 (評分 `60%`) (交易公司內部平台軌道)
- [squarepoint_capital/software_developer.internal_compute_frameworks_cpp.md](squarepoint_capital/software_developer.internal_compute_frameworks_cpp.md) - Squarepoint ICF C++ 版; `strong` 不算硬性門檻, 語言條目給 `80%` (交易公司內部平台軌道)
- [squarepoint_capital/software_developer.internal_compute_frameworks_rust.md](squarepoint_capital/software_developer.internal_compute_frameworks_rust.md) - Squarepoint ICF Rust 版; C++ 前提給 `80%`, 加分項 Rust 給 `60%`, K8s 只到部署 (交易公司內部平台軌道)
- [archived/google/senior_forward_deployed_engineer.google_cloud_ai.md](archived/google/senior_forward_deployed_engineer.google_cloud_ai.md) - Google Cloud GenAI FDE 大中華區戰略客戶落地與外部交付舉證 (前線部署工程軌道)

- [Google - Staff Software Engineer, Consumer Payments (Growth)](google/staff_software_engineer.consumer_payments_growth.md) - 2026-12-06 新收, 分數 `78`, 分軌 `business`
- [Google - Senior Software Engineer, Cloud Networking (Mandarin, English)](google/senior_software_engineer.cloud_networking_interconnect.md) - 2026-12-06 新收, 分數 `64`, 分軌 `infra`
- [Google - Senior Software Engineer, Android Trust](google/senior_software_engineer.android_trust.md) - 2026-12-06 新收, 分數 `55`, 分軌 `infra`
- [Squarepoint Capital - Trade Flow Support - Trading Infrastructure Support Lead](squarepoint_capital/trading_infrastructure_support_lead.trade_flow_support.md) - 2026-12-06 確認仍開, 從封存移回, 分數 `65`, 分軌 `infra`
- [Squarepoint Capital - Trade Flow Support - Trading Infrastructure Support](squarepoint_capital/trading_infrastructure_support_engineer.trade_flow_support.md) - 2026-12-06 新收, 分數 `54`, 分軌 `infra`
- [Squarepoint Capital - Software Developer - Risk Reliability](squarepoint_capital/software_developer.risk_reliability.md) - 2026-12-06 新收, 2026-12-06 依通用 Python 規則重評為 `67`, 分軌 `infra`
- [Squarepoint Capital - Software Developer - Data Reliability](squarepoint_capital/software_developer.data_reliability.md) - 2026-12-06 新收, 2026-12-06 依通用 Python 規則重評為 `70`, 分軌 `infra`
- [Squarepoint Capital - Software Developer - Data Platform](squarepoint_capital/software_developer.data_platform.md) - 2026-12-06 新收, 分數 `68`, 分軌 `infra`
- [Squarepoint Capital - Software Developer - Core Data](squarepoint_capital/software_developer.core_data.md) - 2026-12-06 新收, 分數 `66`, 分軌 `business`
- [Squarepoint Capital - Software Developer - Data Products and Services](squarepoint_capital/software_developer.data_products_and_services.md) - 2026-12-06 新收, 分數 `61`, 分軌 `business`
- [Squarepoint Capital - Platform Compute Specialist](squarepoint_capital/platform_compute_specialist.platform_compute.md) - 2026-12-06 新收, 分數 `55`, 分軌 `infra`
- [Squarepoint Capital - Software Developer - Internal Compute Frameworks (Python)](squarepoint_capital/software_developer.internal_compute_frameworks_python.md) - 2026-12-06 新收, 分數 `64`, 分軌 `infra`
- [Squarepoint Capital - Software Developer - Internal Compute Frameworks (C++)](squarepoint_capital/software_developer.internal_compute_frameworks_cpp.md) - 2026-12-07 新收, 分數 `68`, 分軌 `infra`
- [Squarepoint Capital - Software Developer - Internal Compute Frameworks (Rust)](squarepoint_capital/software_developer.internal_compute_frameworks_rust.md) - 2026-12-07 新收, 分數 `62`, 分軌 `infra`
- [Jump Trading Group - Senior Software Engineer](jump_trading/senior_software_engineer.core_development.md) - 2026-12-06 確認仍開並從封存移回, 依通用 Python 規則 (C++ 或 Python) 重評為 `66`
- [Google - Senior Software Engineer, Cloud AI/ML Infrastructure](google/senior_software_engineer.cloud_aiml_infrastructure.md) - 2026-12-06 新收, 分數 `58`, 分軌 `infra`, 地點台北 (需搬遷)
- [Google - Senior Software Engineering Manager, GKE APAC](google/senior_software_engineering_manager.gke_apac.md) - 2026-12-06 新收, 分數 `52`, 分軌 `infra`, 地點台北 (需搬遷)
- [Google - Software Engineer III, Google Payments, Growth](google/software_engineer_iii.google_payments_growth.md) - 2026-12-07 新收, 分數 `74`, 分軌 `business`
- [Google - Software Engineer, Finance and Growth Platform, Payments](google/software_engineer.finance_growth_platform_payments.md) - 2026-12-07 新收, 分數 `72`, 分軌 `business`
- [Google - Software Engineer III, Emergent AI Infrastructure, Google Cloud](google/software_engineer_iii.emergent_ai_infrastructure.md) - 2026-12-07 新收, 分數 `72`, 分軌 `infra`, 地點台北 (需搬遷)
- [Google - Software Engineer, Google Ads](google/software_engineer.google_ads.md) - 2026-12-07 新收, 分數 `70`, 分軌 `business`
- [Google - Software Engineer III, Full Stack](google/software_engineer_iii.full_stack_payments_tokenization.md) - 2026-12-07 新收, 分數 `66`, 分軌 `business`
- [Google - Customer Solutions Engineer, Infrastructure Modernization, Google Cloud (Mandarin, English)](google/customer_solutions_engineer.infrastructure_mandarin.md) - 2026-12-07 新收, 分數 `58`, 分軌 `infra`, 客戶面向技術支援職系
- [Google - Technical Solutions Engineer, Infrastructure, Google Cloud (English)](google/technical_solutions_engineer.infrastructure_data_center.md) - 2026-12-07 新收, 分數 `56`, 分軌 `infra`, 客戶面向技術支援職系
- [Google - Software Engineering Manager, Cloud Diagnostics](google/software_engineering_manager.cloud_diagnostics.md) - 2026-12-07 新收, 分數 `54`, 分軌 `infra`, 地點台北 (需搬遷)
- [Google - Forward Deployed Engineering Manager, Applied AI, Google Cloud](google/forward_deployed_engineering_manager.applied_ai.md) - 2026-12-07 新收, 分數 `54`, 分軌 `business`, 客戶面向 FDE 職系
- [Google - Technical Solutions Engineer, Cloud Billing](google/technical_solutions_engineer.cloud_billing.md) - 2026-12-07 新收, 分數 `54`, 分軌 `business`, 客戶面向技術支援職系
- [Google - Forward Deployed Engineer, Generative AI, Google Cloud (Mandarin, English)](google/forward_deployed_engineer.generative_ai_mandarin.md) - 2026-12-07 新收, 分數 `52`, 分軌 `business`, 客戶面向 FDE 職系
- [Airwallex - Senior Software Engineer, Growth](airwallex/senior_software_engineer.growth_backend.md) - 2026-12-07 新收, 分數 `80`, 分軌 `business`
- [Airwallex - Senior Software Engineer, Frontend, Growth](airwallex/senior_software_engineer.growth_frontend.md) - 2026-12-07 新收, 分數 `38`, 分軌 `business`
- [Airwallex - Engineering Lead, Full Stack, Growth Team](airwallex/engineering_lead.full_stack_growth.md) - 2026-12-07 新收, 分數 `45`, 分軌 `business`
- [Airwallex - Senior Software Engineer - Financial Platform](airwallex/senior_software_engineer.financial_platform.md) - 2026-12-07 新收, 分數 `84`, 分軌 `infra`
- [Airwallex - Software Engineer II - Financial Platform](airwallex/software_engineer_ii.financial_platform.md) - 2026-12-07 新收, 分數 `84`, 分軌 `infra`
- [Airwallex - Staff Software Engineer Backend, Billing](airwallex/staff_software_engineer.billing_backend.md) - 2026-12-07 新收, 分數 `58`, 分軌 `business`
- [Airwallex - Software Engineer Backend, Billing](airwallex/software_engineer_backend.billing.md) - 2026-12-07 新收, 分數 `72`, 分軌 `business`
- [Airwallex - Senior Software Engineer, Billing (Frontend)](airwallex/senior_software_engineer.billing_frontend.md) - 2026-12-07 新收, 分數 `35`, 分軌 `business`
- [Airwallex - Engineering Director, Org & Identity](airwallex/engineering_director.org_identity.md) - 2026-12-07 新收, 分數 `45`, 分軌 `infra`
- [Airwallex - (Senior) iOS Engineer, Mobile - Identity & Org](airwallex/senior_ios_engineer.mobile_identity_org.md) - 2026-12-07 新收, 分數 `25`, 分軌 `business`
- [Airwallex - Senior Software Engineer, Lending](airwallex/senior_software_engineer.lending.md) - 2026-12-07 新收, 分數 `80`, 分軌 `business`
- [Airwallex - Senior Software Engineer, Lending Platform](airwallex/senior_software_engineer.lending_platform.md) - 2026-12-07 新收, 分數 `80`, 分軌 `business`
- [Airwallex - Staff Software Engineer, Lending](airwallex/staff_software_engineer.lending.md) - 2026-12-07 新收, 分數 `78`, 分軌 `business`
- [Airwallex - Staff Software Engineer, Lending Platform](airwallex/staff_software_engineer.lending_platform.md) - 2026-12-07 新收, 分數 `78`, 分軌 `business`
- [Airwallex - Engineering Director, Payments Platform](airwallex/engineering_director.payments_platform.md) - 2026-12-07 新收, 分數 `52`, 分軌 `business`
- [Airwallex - Head of Engineering, Payments Platform](airwallex/head_of_engineering.payments_platform.md) - 2026-12-07 新收, 分數 `52`, 分軌 `business`
- [Airwallex - Senior Mobile Engineer (iOS), Global Payments](airwallex/senior_mobile_engineer_ios.global_payments.md) - 2026-12-07 新收, 分數 `25`, 分軌 `business`
- [Airwallex - Senior Engineering Manager, Issuing Platform](airwallex/senior_engineering_manager.issuing_platform.md) - 2026-12-07 新收, 分數 `66`, 分軌 `business`
- [Airwallex - Software Engineer, Risk](airwallex/software_engineer.risk.md) - 2026-12-07 新收, 分數 `72`, 分軌 `business`
- [Airwallex - Senior Software Engineer, Risk](airwallex/senior_software_engineer.risk.md) - 2026-12-07 新收, 分數 `70`, 分軌 `business`
- [Airwallex - Staff Software Engineer, Risk](airwallex/staff_software_engineer.risk.md) - 2026-12-07 新收, 分數 `68`, 分軌 `business`
- [Airwallex - Engineering Lead / Manager, KYC](airwallex/engineering_lead_manager.kyc.md) - 2026-12-07 新收, 分數 `75`, 分軌 `business`
- [Airwallex - Senior Data Engineer, Knowledge Platform](airwallex/senior_data_engineer.knowledge_platform.md) - 2026-12-07 新收, 分數 `52`, 分軌 `infra`
- [Airwallex - Staff Data Platform Engineer, Knowledge Platform](airwallex/staff_data_platform_engineer.knowledge_platform.md) - 2026-12-07 新收, 分數 `66`, 分軌 `infra`
- [Airwallex - Senior Data Platform Engineer, Knowledge Platform & AI Enablement](airwallex/senior_data_platform_engineer.knowledge_platform_ai_enablement.md) - 2026-12-07 新收, 分數 `52`, 分軌 `infra`
- [Airwallex - Staff Data Engineer, Data and AI, Customer Data Platform](airwallex/staff_data_engineer.customer_data_platform.md) - 2026-12-07 新收, 分數 `40`, 分軌 `business`
- [Airwallex - Senior Data Engineer, Data and AI, Customer Data Platform](airwallex/senior_data_engineer.customer_data_platform.md) - 2026-12-07 新收, 分數 `46`, 分軌 `business`
- [Airwallex - Senior Software Engineer, Ecosystem](airwallex/senior_software_engineer.ecosystem.md) - 2026-12-07 新收, 分數 `58`, 分軌 `business`
- [Airwallex - Software Engineer, Ecosystem](airwallex/software_engineer.ecosystem.md) - 2026-12-07 新收, 分數 `58`, 分軌 `business`
- [Airwallex - Software Engineer, Developer Experience](airwallex/software_engineer.developer_experience.md) - 2026-12-07 新收, 分數 `76`, 分軌 `infra`
- [Airwallex - Senior Salesforce Engineer, Growth](airwallex/senior_salesforce_engineer.growth.md) - 2026-12-07 新收, 分數 `40`, 分軌 `business`
- [Airwallex - Staff Data Scientist, Algorithm, Financial Markets](airwallex/staff_data_scientist.algorithm_financial_markets.md) - 2026-12-07 新收, 分數 `15`, 分軌 `business`
- [Airwallex - Staff Software Engineer, Spend](airwallex/staff_software_engineer.spend.md) - 2026-12-07 新收, 分數 `78`, 分軌 `business`
- [Airwallex - Staff Product Security Engineer](airwallex/staff_product_security_engineer.information_security.md) - 2026-12-07 新收, 分數 `15`, 分軌 `infra`
- [Airwallex - Staff Corporate Security Engineer](airwallex/staff_corporate_security_engineer.information_security.md) - 2026-12-07 新收, 分數 `12`, 分軌 `infra`
- [Airwallex - Senior AI Engineer](airwallex/senior_ai_engineer.ai.md) - 2026-12-07 新收, 分數 `62`, 分軌 `business`
- [Airwallex - Senior Software Engineer, Infrastructure (Cloud Platform)](airwallex/senior_software_engineer.infrastructure_cloud_platform.md) - 2026-12-07 新收, 分數 `72`, 分軌 `infra`
- [Airwallex - Senior Software Engineer, Infra (Cloud & Security)](airwallex/senior_software_engineer.infra_cloud_security.md) - 2026-12-07 新收, 分數 `56`, 分軌 `infra`
- [Airwallex - Senior Software Engineer, Backend - Regulatory Reporting](airwallex/senior_software_engineer.regulatory_reporting.md) - 2026-12-07 新收, 分數 `74`, 分軌 `business`
- [Apple - Machine Learning Engineering Manager](apple/machine_learning_engineering_manager.md) - 2026-11-27 新收, 分數 `54`
- [Microsoft - Senior Software Engineer](microsoft/senior_software_engineer.singapore.md) - 2026-11-27 新收, 分數 `60`
- [Microsoft - Principal Software Engineer](microsoft/principal_software_engineer.singapore.md) - 2026-11-27 新收, 分數 `55`
- [Grab - Senior Software Engineering Manager](grab/senior_software_engineering_manager.md) - 2026-11-27 新收, 分數 `63`
- [Citibank - Equity Derivatives Senior Java Developer](citibank/senior_java_developer.equity_derivatives.md) - 2026-11-27 新收, 分數 `67`
- [GovTech - Principal Software Engineer - TradeNet](govtech/principal_software_engineer.tradenet.md) - 2026-11-27 新收, 分數 `55`
- [GovTech - Staff / Principal Software Engineer, Ministry of Education](govtech/staff_principal_software_engineer.ministry_of_education.md) - 2026-11-27 新收, 分數 `63`
- [Rakuten - Principal Engineering Manager](rakuten/principal_engineering_manager.md) - 2026-11-27 新收, 分數 `56`
- [Airwallex - Lead AI Engineer](airwallex/lead_ai_engineer.ai.md) - 2026-11-27 新收, 分數 `62`
- [Airwallex - Senior Software Engineer, Machine Learning Platform](airwallex/senior_software_engineer.machine_learning_platform.md) - 2026-11-27 新收, 分數 `55`
- [Motional - Principal Software Engineer - Data & ML Systems (Behaviors)](motional/principal_software_engineer.data_ml_systems.md) - 2026-11-27 新收, 分數 `51`
- [Keysight - Senior R&D AI Software Development Engineer](keysight/senior_rd_ai_software_engineer.md) - 2026-11-27 新收, 分數 `54`
- [Stripe - Engineering Manager, Money as a Service (MaaS)](stripe/engineering_manager.money_as_a_service.md) - 2026-11-27 新收, 分數 `62`
- [Binance - Senior Software Engineer – Developer Experience & Supply Chain Security](binance/senior_software_engineer.developer_experience.md) - 2026-11-27 新收, 分數 `70`
- [Databricks - Sr. Staff Forward Deployed Engineer](databricks/senior_staff_forward_deployed_engineer.md) - 2026-11-27 新收, 分數 `61`
- [GovTech - Engineering Manager, Cloud Programme](govtech/engineering_manager.cloud_programme.md) - 2026-11-27 新收, 分數 `53`
- [GovTech - Principal Platform Infrastructure Engineer](govtech/principal_platform_infrastructure_engineer.md) - 2026-11-27 新收, 分數 `58`
- [GovTech - Technical Lead, ECMP, BookingSG](govtech/technical_lead.ecmp_bookingsg.md) - 2026-12-04 新收, 分數 `62`, 近年生產級 `React` / `Next.js` 網頁應用缺口 (公共部門產品 Technical Lead, 非職級兩級跨越)
- [GovTech - Senior/Staff Software Engineer, Platform Engineering, Singpass](govtech/senior_staff_software_engineer.singpass_platform.md) - 2026-11-27 新收, 分數 `63`
- [OKX - Principal AI Engineer, AI Agent Development](okx/principal_ai_engineer.ai_agent_development.md) - 2026-11-27 新收, 分數 `54`
- [Snowflake - Senior AI/ML Architect, Applied Field Engineering/Field CTO](snowflake/senior_ai_ml_architect.applied_field_engineering.md) - 2026-11-27 新收, 分數 `44`
- [Amazon Web Services - Sr Forward Deployed Engineer, AWS Forward Deployed Engineering](amazon/senior_forward_deployed_engineer.aws.md) - 2026-11-27 新收, 分數 `63`

以下為`獨立檔案`的舊式缺口分析, 尚未收回本文:

- [archived/societe_generale/gap_analysis_and_study_map.md](archived/societe_generale/gap_analysis_and_study_map.md) - Societe Generale FIC Automated Trading (C++ 與低延遲交易領域)

## 資料欄位 (Schema)

每份 JD 以 YAML front matter 作為`單一事實來源`, 排序總表由其產生, 不手工維護.

| 欄位 | 列舉值或格式 |
| --- | --- |
| `role_type` | `ic`, `staff_ic`, `architect`, `lead`, `manager`, `director`, `program_manager`, `pre_sales`, `strategy_lead` |
| `role_facing` | `internal`, `customer_facing` |
| `domain` | `payments`, `security`, `data_ai`, `ml_infra`, `low_latency_trading`, `cloud_platform`, `crypto`, `consulting_delivery`, `null` |
| `source` | `greenhouse`, `ashby`, `mycareersfuture`, `direct` |
| `education` | `master_cs`, `master`, `bachelor_cs`, `bachelor_stem`, `bachelor`, `null` |
| `status` | `not_applied`, `shortlisted`, `applied`, `screening`, `interviewing`, `offer`, `rejected`, `withdrawn`, `closed` |
| `min_years`, `score` | 整數, 未載明為 `null` |
| `posted`, `expiry`, `fetched`, `status_updated` | `YYYY-MM-DD`, 未載明為 `null` |
| `created` | `YYYY-MM-DD`, 建檔當天寫入且不再改動; 早於 3 個月且非投遞中者移入 `archived/<company>/` |

本文區塊固定為: `評估摘要` (blockquote) → `基本資訊` → `團隊背景` (選備) → `崗位職責` →
`任職要求` → `缺口分析` (選備) → `角色評估`, `機會`, `路線圖` (選備, 由 `job-analyze` skill 產出) → `我的對位敘事`.
`任職要求` 一律正規化為 `硬性要求 (Must-have)`, `加分要求 (Preferred)`, `其他條件 (Other)` 三塊,
各家 JD 的原始標題以 `— 原文` 保留.
