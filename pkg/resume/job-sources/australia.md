# 澳洲求職來源 (Australia)

澳洲的職缺網站, 澳洲本土科技 / 金融科技 / 銀行科技團隊, 在澳洲有工程職缺的跨國公司, 以及工作權提醒. 跨國公司的完整資料在 [multinationals.md](multinationals.md), 本檔只列澳洲相關的部分.

最後實測: 2026-12-09 (box 環境, `curl` + 公開 ATS API, 無瀏覽器). `存取` 是本輪 `curl` 結果; `403` / `429` 多半是擋非瀏覽器請求, URL 仍可用.

## 1. 職缺網站

| 網站 | URL | 類型 | 存取 | 備註 |
| --- | --- | --- | --- | --- |
| SEEK | https://au.seek.com/ | 澳洲最大綜合求職網站 | `200` | `www.seek.com.au` 本輪 `403`, `au.seek.com` `200`, 用後者. 有簽證擔保關鍵字彙整頁: https://au.seek.com/visa-sponsored-jobs (本輪顯示 `105 Visa Sponsored jobs`) |
| LinkedIn Jobs (澳洲) | https://www.linkedin.com/jobs/search/?location=Australia | 綜合, 外商多 | `200` | 訪客搜尋 API 可用但常 `429`, 需間隔 |
| Indeed Australia | https://au.indeed.com/ | 綜合彙整 | `403` | Security Check 頁, 需瀏覽器 |
| Jora | https://au.jora.com/ | 彙整 (SEEK 旗下) | `403` | Cloudflare 頁, 需瀏覽器 |
| Wellfound (澳洲) | https://wellfound.com/location/australia | 新創 | `200` | — |
| Built In (澳洲) | https://builtin.com/jobs?country=AUS | 科技 | `200` | job-discover 腳本已支援 `builtin`, 參數 `country=AUS` |
| Built In Sydney | https://builtinsydney.au/jobs | 科技 (雪梨) | `200` | — |
| Glassdoor Australia | https://www.glassdoor.com.au/ | 綜合 + 公司評價 | `403` | Security 頁 |
| Workforce Australia | https://www.workforceaustralia.gov.au/individuals/jobs/search | 政府求職服務 | `200` | — |
| APS Jobs | https://www.apsjobs.gov.au/s/ | 澳洲聯邦政府職缺 | `200` | 澳洲聯邦公部門職缺 |
| Adzuna Australia | https://www.adzuna.com.au/ | 彙整 | `403` | — |
| CareerOne | https://www.careerone.com.au/ | 綜合 | `403` | Cloudflare 頁 |
| Hatch | https://hatch.team/ | 澳洲新創求職平台 | `200` | 頁面內容偏實習 / 畢業生 / 初期職涯, 資深職缺少 |

## 2. 澳洲本土科技 / 金融科技 / 銀行

`跨國` 表示該公司也列在 [multinationals.md](multinationals.md). `本輪工程職缺` 只寫本輪在官方職缺頁看到的.

| 公司 | 標記 | 官方職缺入口 | 存取 | 本輪工程職缺 | 備註 |
| --- | --- | --- | --- | --- | --- |
| Atlassian | `跨國` | https://www.atlassian.com/company/careers/all-jobs | `200` | 本輪工程職缺地點在美國 / 印度 / 加拿大等, 澳洲地點職缺非工程 | 雪梨創立 |
| Canva | `跨國` | https://www.lifeatcanva.com/en/jobs/ | `200` | `Staff Software Engineer - Export, Sydney` | 雪梨創立 |
| Airwallex | `跨國` | https://jobs.ashbyhq.com/airwallex | `200` | AU `Senior Software Engineer, Spend` (Melbourne) | 墨爾本創立 |
| Xero | `跨國` | https://careers.xero.com/ | `200` | AU Sydney / Melbourne 多筆, 含 `Lead/Staff Engineer - Making Payments` | 紐西蘭創立 |
| Block (Afterpay, Cash App, Square) | `跨國` | https://block.xyz/careers/jobs | `200` | Melbourne `Software Engineer, Financial Platform - Issuing`, `Staff Software Engineer, Financial Platform - Issuing` | Afterpay 澳洲創立 |
| Zip Co | 澳洲 | https://zip.co/careers , 職缺板 https://job-boards.greenhouse.io/zipcolimited | `200` | Sydney `Staff Engineer - Payments`; `Director, Engineering – Merchant & Payments` (Melbourne; Sydney) | 注意: Ashby `zip` 是另一家美國公司, 不要混用 |
| Tyro Payments | 澳洲 | https://careers.tyro.com/jobs | `200` | Sydney `Engineering Lead- Core Payments` | Teamtailor |
| REA Group | 澳洲 | https://www.rea-group.com/careers/jobs/ | `200` | `Senior Software Engineer - Machine Learning`, `Engineering Manager - Machine Learning` | — |
| SEEK (公司本身) | 澳洲 | https://au.seek.com/SEEK-jobs/at-this-company | `200` | Melbourne 有 Security Engineer 職缺 (`Security Engineer - Cloud`, `Senior Security Engineer - Product`) | 本輪未看到 backend 職稱 |
| Linktree | 澳洲 | https://linktr.ee/about/careers | `200` | `Senior Full Stack Engineer` (Melbourne, Sydney) | 部分工程職缺在美國 |
| Mitti (by SafetyCulture) | 澳洲 | https://mitti.com/jobs , 職缺板 https://jobs.ashbyhq.com/mitti | `200` | Sydney `Staff Machine Learning Engineer - Search` | `safetyculture.com/careers/` 會導向 `mitti.com/careers` |
| Culture Amp | 澳洲 | https://job-boards.greenhouse.io/cultureamp | `200` | 本輪澳洲職缺非工程 (People Scientist 等) | — |
| Airtasker | 澳洲 | https://jobs.ashbyhq.com/airtasker | `200` | Sydney `Data Platform Engineer` | — |
| Immutable | 澳洲 | https://www.immutable.com/careers , 職缺板 https://jobs.lever.co/immutable | `200` | Sydney `Engineering Manager`, `Senior Product Security Engineer` | Web3 遊戲 |
| Deputy | 澳洲 | https://www.deputy.com/au/careers | `200` | 本輪只有 `Workplace Experience Manager` (Sydney) | — |
| Employment Hero | 澳洲 | https://employmenthero.com/jobs/ | `200` | 本輪未看到工程職稱 | 同時是求職平台 |
| Rokt | 澳洲創立, 職缺分布 US / JP / DE / UK / AU (未列入跨國總表) | https://www.rokt.com/company/careers , 職缺板 https://apply.workable.com/rokt/ | `200` | Sydney 只有 `Strategic Account Manager` | 雪梨創立 |
| WiseTech Global | 澳洲 | https://www.wisetechglobal.com/careers/current-openings/ | `200` (Incapsula 挑戰頁) | 無法核對 | 頁面嵌 SmartRecruiters widget |
| Commonwealth Bank (CBA) | 澳洲 | https://www.commbank.com.au/about-us/careers.html | `200` | LinkedIn 訪客搜尋看到 CBA Melbourne 軟體工程職缺卡片 | 職缺板 Workday `cba.wd3.myworkdayjobs.com/CommBank_Careers` 本輪 `429` |
| ANZ | 澳洲 | https://careers.anz.com/go/ANZ-Jobs-List/4739210/ | `200` | `Software Engineer, Android` | — |
| NAB | 澳洲 | https://nab.eightfold.ai/careers | `200` | 本輪未核對 | `careers.nab.com.au` 本輪 `403` |
| Westpac | 澳洲 | https://ebuu.fa.ap1.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/jobs | `200` | Sydney `Senior Engineer`, `Senior AI Native Full Stack Engineer`, `Chief Engineer - Merchant Acquiring` 等 | Oracle Cloud HCM |
| Macquarie Group | `跨國` | https://recruitment.macquarie.com/careers | `200` | 多筆 `Software Engineer`, `Software Engineer - Reliability`, 地點含 Sydney Office | 雪梨總部 |

## 3. 在澳洲有工程職缺的跨國公司

資料來源: [multinationals.md](multinationals.md) 的 `AU` 欄. 只列 `✓` 與 `✓*`.

| 公司 | 標記 | AU | 全球職缺入口 | 本輪澳洲工程職缺 |
| --- | --- | --- | --- | --- |
| Google | `跨國` | ✓ | https://www.google.com/about/careers/applications/jobs/results | Sydney `Software Engineer, Android Site Reliability Engineering`, `Senior Software Engineer, iOS, Google Photos` |
| Amazon / AWS | `跨國` | ✓ | https://www.amazon.jobs/en | Sydney / Melbourne 多筆 SDE |
| Oracle | `跨國` | ✓ | https://careers.oracle.com | North Ryde `Principal Systems Software Engineer` |
| IBM | `跨國` | ✓ | https://www.ibm.com/careers | Sydney `Application Developer-Azure Cloud Migration` |
| ByteDance / TikTok | `跨國` | ✓ | https://lifeattiktok.com | Sydney `Backend Software Engineer, TikTok Live Foundation`, LinkedIn 另見 `Backend Engineer - TikTok LIVE Revenue (Sydney)` |
| Stripe | `跨國` | ✓ | https://stripe.com/jobs | Sydney `Software Engineer, Core Infrastructure` |
| Airwallex | `跨國` | ✓ | https://jobs.ashbyhq.com/airwallex | Melbourne `Senior Software Engineer, Spend` |
| Block (Cash App, Afterpay) | `跨國` | ✓ | https://block.xyz/careers/jobs | Melbourne `Staff Software Engineer, Financial Platform - Issuing` |
| JPMorganChase | `跨國` | ✓ | https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/jobs | Sydney `Software Engineer III, Securities Services` |
| Macquarie Group | `跨國` | ✓ | https://recruitment.macquarie.com/careers | Sydney `Software Engineer` 多筆 |
| Canva | `跨國` | ✓ | https://www.lifeatcanva.com/en/jobs/ | Sydney `Staff Software Engineer - Export` |
| Xero | `跨國` | ✓ | https://careers.xero.com/ | Sydney / Melbourne 多筆工程職缺 |
| Snowflake | `跨國` | ✓ | https://jobs.ashbyhq.com/snowflake | Sydney `Director of Engineering, Frontier Engineering` |
| MongoDB | `跨國` | ✓ | https://www.mongodb.com/careers | Sydney `Software Engineer 3` |
| Elastic | `跨國` | ✓ | https://www.elastic.co/careers | `Senior Site Reliability Engineer (Hosted Infra)` (Australia) |
| NVIDIA | `跨國` | ✓* | https://www.nvidia.com/en-us/about-nvidia/careers/ | 澳洲職缺多為 Solutions Architect |
| OpenAI | `跨國` | ✓* | https://openai.com/careers/ | Sydney `Applied AI Engineer`, `Forward Deployed Engineer - Sydney` |
| Anthropic | `跨國` | ✓* | https://www.anthropic.com/careers | Sydney `Applied AI Architect` |
| Databricks | `跨國` | ✓* | https://www.databricks.com/company/careers/open-positions | Sydney Forward Deployed / Support Engineering |
| Datadog | `跨國` | ✓* | https://careers.datadoghq.com | Sydney Technical Escalations Engineer |
| Ripple | `跨國` | ✓* | https://ripple.com/careers/ | Sydney `Senior Cloud Architect`, `Staff Cloud Architect` |
| Binance | `跨國` | ✓* | https://job-boards.eu.greenhouse.io/binance | 多國地點清單含 Australia, 無法確認駐點 |

本輪沒看到澳洲工程職缺 (`—`) 的跨國公司仍列在總表, 之後掃描時再補查: 例如 Microsoft, Meta, Apple, Salesforce, Visa, Mastercard, PayPal, Wise, Adyen, Atlassian.

## 4. 工作權提醒

- 使用者是`新加坡 PR`, 新加坡 PR 不等於澳洲工作權. 在澳洲工作一般需要雇主擔保的簽證, 主要是 `Skills in Demand (subclass 482)` 簽證 (分 Core skills stream, Specialist skills stream, Labour agreement stream). 官方頁: https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/skills-in-demand-visa-subclass-482 . 是否符合資格, 薪資門檻以官方頁為準 (官方頁註明 2026-07-01 起技術簽證收入門檻調整).
- `SEEK`: 沒有確認到獨立的簽證擔保篩選器; 可用關鍵字 `visa sponsorship`, `482`, `sponsorship` 搜尋, 或看彙整頁 https://au.seek.com/visa-sponsored-jobs .
- `LinkedIn`, `Indeed`: 本輪沒有確認到可用的澳洲簽證擔保篩選器. 用關鍵字 `visa sponsorship` / `482 sponsorship` 搭配職稱搜尋.
- `Approved sponsors`: Home Affairs 曾透過 FOI 公開 approved sponsor 名單 (2025 disclosure log: https://www.homeaffairs.gov.au/access-and-accountability/freedom-of-information/disclosure-logs/2025 ). 名單是某個時間點的快照, 而且`在名單上`不等於該公司願意為這個職缺擔保.
- 職缺原文寫 `full working rights required`, `Australian citizens or permanent residents only` 的, 通常不擔保.
- 本輪`沒有`逐家查證哪些公司公開表示願意擔保, 所以本目錄不標任何公司的擔保狀態.
- 部分澳洲職缺要求安全審查 (例如 LinkedIn 上看到 Accenture 的 `.NET` 職缺寫 `AU citizen with security clearance`), 這類職缺對非公民不利.
