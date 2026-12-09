# 跨國公司總表 (Multinationals)

換國家找工作時先看這份: 每家都標 `跨國`, 附全球職缺入口, 以及在 SG / TW / AU 是否看到工程職缺. 各國檔 (例如 [australia.md](australia.md)) 只引用本表, 不另外維護跨國公司清單.

最後實測: 2026-12-09 (box 環境, `curl` + 公開 ATS API, 無瀏覽器). 標記規則見 [README.md](README.md#標記規則): `✓` 該國有工程職缺, `✓*` 職稱含 engineer 但非產品軟體工程 (Solutions / Applied AI / FDE / Support 等), `—` 本輪沒看到 (不代表沒有).

`存取` 是本輪對`全球職缺入口`的 `curl` 結果. `JD 庫` 表示 `pkg/resume/jd/<company>/` (含 `archived/`) 已有該公司 JD 檔.

## 大型科技

| 公司 | 標記 | 全球職缺入口 | 存取 | SG | TW | AU | 本輪證據 / 備註 | JD 庫 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Google | `跨國` | https://www.google.com/about/careers/applications/jobs/results | `200` | ✓ | ✓ | ✓ | 地點篩選 `location=Australia` 看到 Sydney `Software Engineer, Android Site Reliability Engineering`, `Senior Software Engineer, iOS, Google Photos`; SG 有 payments 相關 SWE; TW 有 AI infrastructure SWE | active + archived |
| Microsoft | `跨國` | https://apply.careers.microsoft.com/careers | `200` | — | — | — | 職缺清單前端載入, API 回 `Not authorized for PCSX`, 本輪無法核對各國工程職缺. 新加坡入口 `?lc=Singapore` 見 job-discover `company.site` | active |
| Amazon / AWS | `跨國` | https://www.amazon.jobs/en | `200` | ✓ | ✓ | ✓ | `search.json` 查 `software development engineer`: AU Sydney / Melbourne 多筆 SDE; TW `Software Development Engineer, Ring Taipei Software team`; SG 有 Infrastructure Reliability Engineer 等 | active + archived |
| Meta | `跨國` | https://www.metacareers.com | `400` | — | — | — | 非瀏覽器請求回 `400`, 本輪無法核對 | active + archived |
| Apple | `跨國` | https://jobs.apple.com | `200` | ✓ | ✓* | — | SG 有 `Software Engineer`; TW 只看到 `Software Engineer Intern, Core OS`; AU 澳洲站 33 筆多為零售, `software engineer` 搜尋無結果 | active + archived |
| NVIDIA | `跨國` | https://www.nvidia.com/en-us/about-nvidia/careers/ | `200` | ✓ | ✓ | ✓* | Workday 站本輪 `429`, 用 Workday CXS 查: TW / SG 有系統軟體工程職缺; AU 12 筆多為 Solutions Architect (遠端澳洲) | active |
| Oracle | `跨國` | https://careers.oracle.com | `200` | ✓ | — | ✓ | Oracle HCM API: AU `Principal Systems Software Engineer` (North Ryde); SG `Senior Autonomous Database Engineer`, `Senior Production Service Developer` | — |
| Salesforce | `跨國` | https://www.salesforce.com/company/careers/ | `200` | — | — | — | Workday 地點篩選有 AU / SG / TW 職缺, 但首頁多為業務與 Solutions Engineer, 本輪未核對到產品軟體工程 | — |
| IBM | `跨國` | https://www.ibm.com/careers | `200` | — | — | ✓ | IBM 搜尋 API: AU `Application Developer-Azure Cloud Migration - Sydney - 9 months FTH` | — |
| SAP | `跨國` | https://jobs.sap.com | `200` | ✓ | — | — | SAP 搜尋 `developer`: SG 有 `Development Expert`; AU 5 筆皆業務 / 顧問 | — |
| ByteDance / TikTok | `跨國` | https://joinbytedance.com , https://lifeattiktok.com | `200` | ✓ | — | ✓ | SG `Software Engineer (Payment Network) - Global Payment`; AU `Backend Software Engineer, TikTok Live Foundation (Sydney)` | active |

## 金融科技 / 支付 / 加密

| 公司 | 標記 | 全球職缺入口 | 存取 | SG | TW | AU | 本輪證據 / 備註 | JD 庫 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Stripe | `跨國` | https://stripe.com/jobs | `200` | ✓ | ✓ | ✓ | Greenhouse `stripe`: SG `Engineering Manager, Payments`; TW `Software Engineer`; AU `Software Engineer, Core Infrastructure` (Sydney), `Staff Engineer, Compute Foundation` | active + archived |
| Airwallex | `跨國` (澳洲墨爾本創立) | https://jobs.ashbyhq.com/airwallex , https://careers.airwallex.com | `200` | ✓ | — | ✓ | Ashby `airwallex`: SG `Senior Software Engineer, Global Payments`; AU `Senior Software Engineer, Spend` (Melbourne) | active + archived |
| Adyen | `跨國` | https://careers.adyen.com | `200` | ✓ | — | — | Greenhouse `adyen`: SG `Team Lead - Software Engineer`; AU Sydney 只有 `Enterprise Account Manager` | active |
| Wise | `跨國` | https://wise.jobs | `200` | ✓ | — | — | SmartRecruiters `Wise`: SG `Staff Software Engineer - APAC Onboarding and KYC`, `Senior Software Engineer - Cards API team`; AU 3 筆皆法遵 / 稽核 | active |
| Block (Square, Cash App, Afterpay) | `跨國` (Afterpay 澳洲創立) | https://block.xyz/careers/jobs | `200` | — | — | ✓ | Greenhouse `block`: AU Melbourne `Software Engineer, Financial Platform - Issuing`, `Staff Software Engineer, Financial Platform - Issuing` | — |
| PayPal | `跨國` | https://careers.pypl.com/home/ | `200` | ✓ | — | — | Workday: SG `Software Engineer`, `Principal Software Engineer`; AU Sydney 皆業務 / 行銷 | — |
| Visa | `跨國` | https://visa.wd5.myworkdayjobs.com/Visa | `200` | ✓ | — | — | Workday: SG 多筆 SW Engineer; AU 16 筆無工程職稱 | active + archived |
| Mastercard | `跨國` | https://careers.mastercard.com/us/en | `200` | — | — | — | Workday: AU 搜尋結果為業務; SG / TW 未核對到工程職稱 | active + archived |
| Thunes | `跨國` | https://job-boards.greenhouse.io/thunes | `200` | ✓ | — | — | Greenhouse `thunes`: SG `Senior Software Engineer (Core)`; AU Sydney `Business Development Director` | active |
| Revolut | `跨國` | https://www.revolut.com/careers/ | `403` | — | — | — | Cloudflare 挑戰頁, 本輪無法核對 | — |
| Checkout.com | `跨國` | https://www.checkout.com/careers , https://jobs.ashbyhq.com/checkout.com | `200` | — | — | — | Ashby: SG / Sydney 職缺為法遵, 行銷, 業務, Sales Engineering | — |
| Coinbase | `跨國` | https://www.coinbase.com/careers | `200` | ✓* | — | — | Greenhouse `coinbase`: `Senior Software Engineer, Native Mobile - International` 地點 `Remote - Singapore`; AU `Remote - Australia` 只有客訴分析 | — |
| Binance | `跨國` | https://job-boards.eu.greenhouse.io/binance | `200` | ✓* | ✓* | ✓* | Greenhouse `binance`: 職缺地點多為多國清單 (含 Australia / Singapore / Taiwan), 工程職稱多為 AI / DevOps / Security, 無法確認實際駐點 | active |
| OKX | `跨國` | https://job-boards.greenhouse.io/okx | `200` | ✓ | — | — | Greenhouse `okx`: SG 多筆工程職缺 | active + archived |
| Ripple | `跨國` | https://ripple.com/careers/ | `200` | — | — | ✓* | Greenhouse `ripple`: Sydney `Senior Cloud Architect`, `Staff Cloud Architect` | — |

## 銀行 (有大型科技團隊)

| 公司 | 標記 | 全球職缺入口 | 存取 | SG | TW | AU | 本輪證據 / 備註 | JD 庫 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| JPMorganChase | `跨國` | https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/jobs | `200` | ✓ | — | ✓ | Oracle HCM API: AU `Software Engineer III, Securities Services` (Sydney); LinkedIn 訪客搜尋 SG 有 `Software Engineer III - Java, Database, AWS` | active + archived |
| Citi | `跨國` | https://jobs.citi.com | `200` | — | — | — | 搜尋頁未正確套用地點篩選, 本輪未核對 | active |
| Standard Chartered | `跨國` | https://jobs.standardchartered.com | `200` | — | — | — | 本輪未核對各國工程職缺 | active |
| HSBC | `跨國` | https://www.hsbc.com/careers | `200` | — | — | — | 本輪未核對 | — |
| Goldman Sachs | `跨國` | https://www.goldmansachs.com/careers | `200` | — | — | — | 本輪未核對 | — |
| Morgan Stanley | `跨國` | https://www.morganstanley.com/people-opportunities | `200` | — | — | — | 本輪未核對 | — |
| Deutsche Bank | `跨國` | https://careers.db.com | `200` | — | — | — | 本輪未核對 | — |
| Macquarie Group | `跨國` (澳洲雪梨總部) | https://recruitment.macquarie.com/careers | `200` | — | — | ✓ | 官方搜尋 `software engineer`: 多筆 `Software Engineer`, `Software Engineer - Reliability`, 地點含 Sydney Office | — |
| American Express | `跨國` | https://www.americanexpress.com/en-us/careers/ | `200` | — | — | — | 本輪未核對 | — |

## 其他科技 (雲端 / 資料 / AI / 平台)

| 公司 | 標記 | 全球職缺入口 | 存取 | SG | TW | AU | 本輪證據 / 備註 | JD 庫 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Atlassian | `跨國` (澳洲雪梨創立) | https://www.atlassian.com/company/careers/all-jobs | `200` | — | — | — | 官方 all-jobs 頁 205 筆: 工程職缺地點為美國 / 印度 / 加拿大 / Poland 等, 澳洲地點 10 筆皆業務 / 顧問 / 資安分析 | — |
| Canva | `跨國` (澳洲雪梨創立) | https://www.lifeatcanva.com/en/jobs/ | `200` | — | — | ✓ | 官方職缺頁 `Staff Software Engineer - Export, Sydney` | — |
| Xero | `跨國` (紐西蘭創立) | https://careers.xero.com | `200` | — | — | ✓ | Ashby `xero`: AU Sydney / Melbourne 多筆工程職缺, 含 `Lead/Staff Engineer - Making Payments` | — |
| Databricks | `跨國` | https://www.databricks.com/company/careers/open-positions | `200` | ✓* | — | ✓* | Greenhouse `databricks`: SG Field Engineering; AU Forward Deployed / Support Engineering | active |
| Snowflake | `跨國` | https://jobs.ashbyhq.com/snowflake | `200` | ✓* | — | ✓ | Ashby `snowflake`: AU Sydney `Director of Engineering, Frontier Engineering`; SG Solution Engineer | active |
| MongoDB | `跨國` | https://www.mongodb.com/careers | `200` | ✓* | — | ✓ | Greenhouse `mongodb`: AU Sydney `Software Engineer 3`; SG Consulting Engineer | — |
| Elastic | `跨國` | https://www.elastic.co/careers | `200` | ✓* | — | ✓ | Greenhouse `elastic`: AU `Senior Site Reliability Engineer (Hosted Infra)`; SG Support Engineer | — |
| Datadog | `跨國` | https://careers.datadoghq.com | `200` | ✓* | — | ✓* | Greenhouse `datadog`: AU Sydney Technical Escalations Engineer; SG Sales Engineering | — |
| OpenAI | `跨國` | https://openai.com/careers/ | `200` | ✓* | — | ✓* | Ashby `openai`: AU `Applied AI Engineer`, `Forward Deployed Engineer - Sydney`; SG Applied AI Engineer | archived |
| Anthropic | `跨國` | https://www.anthropic.com/careers | `200` | — | — | ✓* | Greenhouse `anthropic`: AU Sydney `Applied AI Architect`; 工程職稱只有 IT Support Engineer | active + archived |
| Coupang | `跨國` | https://www.coupang.jobs | `200` | ✓ | — | — | Greenhouse `coupang`: SG `Director - Backend Engineering (Infrastructure)` 等 | active |
| Agoda | `跨國` | https://careersatagoda.com | `200` | ✓ | — | — | Greenhouse `agoda`: SG `Staff Software Engineer, GenAI` | active |
| Grab | `跨國` | https://www.grab.careers | `200` | ✓ | — | — | SmartRecruiters `Grab`: SG `Lead Software Engineer, Backend` 等 | active + archived |
| Airbnb | `跨國` | https://careers.airbnb.com | `200` | — | — | — | Greenhouse `airbnb`: AU Sydney 職缺非工程 | — |
| Cloudflare | `跨國` | https://www.cloudflare.com/careers/jobs/ | `200` | — | — | — | Greenhouse `cloudflare`: SG 只有 Deal Desk Manager | — |
| Shopify | `跨國` | https://www.shopify.com/careers | `200` | — | — | — | 本輪未核對各國工程職缺 | active |
| Adobe | `跨國` | https://careers.adobe.com | `200` | — | — | — | 本輪未核對 | — |
| Thoughtworks | `跨國` | https://www.thoughtworks.com/careers | `200` | — | — | — | 本輪未核對 | archived |

## 統計 (2026-12-09)

| 項目 | 數量 |
| --- | --- |
| 跨國公司總數 | 53 |
| AU `✓` 有工程職缺 | 15 (Google, Amazon / AWS, Oracle, IBM, ByteDance / TikTok, Stripe, Airwallex, Block, JPMorganChase, Macquarie, Canva, Xero, Snowflake, MongoDB, Elastic) |
| AU `✓*` 非產品軟體工程 | 7 (NVIDIA, Binance, Ripple, Databricks, Datadog, OpenAI, Anthropic) |
| SG `✓` | 19 |
| SG `✓*` | 8 |
| TW `✓` | 4 (Google, Amazon / AWS, NVIDIA, Stripe) |
| TW `✓*` | 2 (Apple, Binance) |

TW 的 `—` 偏多, 主要是本輪沒有逐家查台灣職缺, 不代表這些公司在台灣沒有工程團隊. 之後掃台灣時補查.
