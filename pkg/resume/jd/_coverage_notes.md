# 蒐集覆蓋範圍與缺口 (Coverage and Gaps)

`蒐集日期`: 2026-12-05 以 JPMorganChase Oracle HCM 公開 API 追加 `1` 檔, 並關閉已投的 AWM Lead Software Engineer. 先前: 2026-12-04 以 job-discover 追加 `10` 檔 (MCF + LinkedIn 訪客 API), 其後再以 Gmail `Work/job` 來源追加 `5` 檔, 同日另以 Dynamite Jobs / Ashby 追加 RevenueCat Site Reliability Engineer - SWE `1` 檔, 同日再以 LinkedIn 職缺通知搜尋頁乾跑追加 `3` 檔 (TikTok Open Platform, OGP HealthTech TLM, GovTech BookingSG). 同日再以 LinkedIn 訪客 API 對 `Senior Software Engineer` / `Senior Backend Engineer` (新加坡) 乾跑追加 `19` 檔. 先前: 2026-11-27 追加新加坡大型雇主 Senior / Staff / Engineering Manager `50` 檔 (全文來自 MyCareersFuture, Greenhouse, Ashby, Amazon jobs JSON). 先前: 2026-09-02 (2026-09-03 追加 Societe Generale 與 Airwallex Billing 兩檔, 2026-09-07 追加 Red Hat 一檔, 2026-09-08 追加 Grab 一檔與 `TSMC 台灣 14 檔`, 2026-09-10 追加 `Meta 6 檔`, 2026-09-11 追加 `CarHarbor 1 檔`, 2026-09-14 追加 `Visa 1 檔`, 2026-09-22 追加 Built In 來源之 `Airwallex 1 檔`, `JPMorganChase 2 檔`, `Mastercard 2 檔`, `Ambiq 1 檔` 與 Google 官方直取之 `Google 1 檔`)


## 2026-12-05 追加 JPMorganChase 官方職缺站 (Oracle HCM)

`選取方式`: 使用者無法登入 JPMC 候選人入口後, 改掃官方職缺站找適合的新加坡職缺, 依 job-discover 評分門檻與 job-analyze 只建檔評分寫入.

`來源`: Oracle HCM 公開 REST `recruitingCEJobRequisitions` / `recruitingCEJobRequisitionDetails`, `siteNumber=CX_1001`, 新加坡 `locationId=300000000289639`. 官網職場類型 faceted 結果全是 On-site, 沒有可應徵新加坡的遠端職缺. 工作地點含 CapitaSpring 與 One@Changi.

`結果`: 新加坡全站 `138` 筆, 其中 Software Engineering `26` 筆. 依規則略過刊登超過 30 天或已過期者後, 新鮮且相關、需讀全文的剩 4 筆軟體/基礎設施職缺 (另有資料中心設施 Director 與支援職, 職涯類型不符, 分數在 `50` 以下, 不建檔).

`新建檔`:

- Software Security Engineer III - Full Stack Developer (`210805725`, `66`, `not_applied`). Cybersecurity & Technology Controls, 2026-11-08 刊登, 2026-12-05 仍開放. 硬性的 Java / 年資 / 基本資安知識達標, 缺口是安全工程本業與企業安全 AI 工作流.

`只列回報, 未建檔 (50-64)`:

- Software Engineer III - Python/Front Office Commodities (`210807117`, `62`). CIB Precious Metals and Agriculture, Athena / Python 前台交易. 硬性接受 Java, 但職稱與團隊以 Python 為主語言 (履歷 Python 只到腳本), 且沒有商品或前台交易經驗. 對照庫內 [Citibank Equity Derivatives Senior Java Developer](citibank/senior_java_developer.equity_derivatives.md) (`67`) 同屬交易領域但語言是 Java, 所以這檔低 5 分, 不過寫入門檻.

`去重 / 合併`: Lead Software Engineer, Infrastructure Platforms 官方編號 `210804768` (2026-11-24 刊登, 未列截止日) 與庫內已有的 MCF 檔 (`MCF-2026-2106296`, `71`, 截止 2026-12-10) 是同一職缺, 就地補上官方連結, 不另建檔.

`伴隨關閉`: Lead Software Engineer, Asset and Wealth Management (Built In `11274262`, 官方 `210789443`, `86`, 2026-09-24 已投). 使用者無法登入候選人入口, 信箱只有收件確認, 已逾 30 天, 依既定規則改 `closed` 並移入 `archived/jpmorgan_chase/`. 官方頁 2026-12-05 仍可讀到這份職缺, 關閉的是申請狀態追蹤, 不是判斷職缺已下架.

`管道`: JPMC 職缺列表與全文可用上述公開 REST, 不需登入. 申請狀態與 my-profile 仍要登入, 本次登入失敗, 沒有改走非公開 API.

## 2026-12-04 追加 Grab FundsCore 兩檔 (SmartRecruiters)

`選取方式`: 使用者指定兩筆 Grab FundsCore Senior Software Engineer, Backend, 依 job-analyze 只建檔評分. 全文來自 SmartRecruiters 公開 API `https://api.smartrecruiters.com/v1/companies/Grab/postings/<id>`, 並用 grab.careers 與職缺頁核對是否仍開放. `source` 寫 `direct`.

`新建檔`:

- FundsCore Recon Platform (`744000162024008`, `REF6137K`, `85`, `not_applied`). 2026-12-04 API `active: true` / `PUBLIC`, grab.careers 與 SmartRecruiters 頁仍開. 原始連結用 [grab.careers](https://www.grab.careers/en/jobs/744000162024008/senior-software-engineer-backend/). 與庫內 Demand Experiences SSE 同職稱不同團隊, 分開建檔.
- FundsCore Payments (`744000161018529`, `REF5888L`, `83`). 建檔當日已下架: API `active: false` / `visibility: INTERNAL` (導向的 `744000161112556` 相同), SmartRecruiters 頁顯示 `This job has expired`, grab.careers 回 404, 公司公開搜尋沒有這筆. 依庫規則寫 `status: closed` 並直接放入 `archived/grab/`, 不進排序總表. 全文仍保留, 供職缺重開時對照.

`管道`: Grab 官方職缺可走 `api.smartrecruiters.com` 與 `www.grab.careers`, 不需登入即可讀公開職缺. 已下架職缺的 API 仍可能回 200 與全文, 必須看 `active` / `visibility` 與頁面過期用語, 不能只憑 HTTP 200.

## 2026-12-04 這批 (job-discover 乾跑建檔)

`選取方式`: 依 `.agents/skills/job-discover` 對 `job.site` 來源做乾跑, 去重後讀全文評分, 使用者核准把前 `10` 檔達門檻職缺以 job-analyze `只建檔評分` 模式寫入. 全文於 2026-12-04 重抓, 十檔當日皆仍開放.

`來源`: MyCareersFuture API `2` 檔 (Grab EM II Transaction Platform, Airwallex Engineering Lead Billing); LinkedIn 訪客職缺 API `8` 檔 (StraitsX, Airwallex Global Payments, Shopify, Coupang, Longbridge, Workato, ByteDance SRE, Rakuten Incentive Platform). Built In 與 Remotive 有掃到重複或低相關, 本批未另建檔. JobStreet / Indeed / FlexJobs 等來源維持阻擋, 見 skill 的 [sites.md](../../.agents/skills/job-discover/references/sites.md).

`新建檔的雇主`: StraitsX, Shopify, Longbridge, Workato 為庫內新公司; Airwallex, Grab, Coupang, ByteDance, Rakuten 為既有公司加檔. Airwallex Billing Lead 與已封存的 Senior / Staff Billing IC 不是同一職級, 分開建檔. Coupang Senior Staff (Pricing) 與庫內兩檔 Staff Backend 不是同一職缺.

`伴隨封存`: 建檔後依 archive_stale 規則 (created 早於 2026-09-04 且非進行中) 移入 archived/ 共 `11` 檔: Airwallex Financial Platform EM, Airwallex IAM EM, OKX AI Application Architect, OKX Kubernetes Staff, OpenAI FDE, OpenAI Applied AI Architect, OpenAI Applied AI Engineer Cyber, Squarepoint Trade Flow Support Lead, Jump Trading SSE, Tower Research Core EM, DRW SSE. 排序總表與相關相對連結已同步.

`注意`: Airwallex Engineering Lead, Billing 的 MCF 截止日為 `2026-12-12`. ByteDance SRE 一檔, 履歷前一份工作即 ByteDance (至 2026/08), 再任政策需先確認.



## 2026-12-04 追加 (LinkedIn Senior Software Engineer / Senior Backend Engineer 乾跑建檔)

`選取方式`: 以 job-discover 的 LinkedIn 訪客 API 對關鍵字 `Senior Software Engineer` 與 `Senior Backend Engineer`, `geoId` `103804675` (新加坡), 7 天與 30 天窗翻頁做乾跑, 去重並評分. 使用者核准把分數 `65` 以上且尚未入庫的 `19` 檔以 job-analyze `只建檔評分` 模式寫入, 明確超過慣例每輪 `10` 檔上限. 2026-12-04 對官方 ATS 或稍早已取回的 LinkedIn 全文確認開放狀態, `19` 檔皆未確認下架, 全部建檔.

`來源與開放狀態` (2026-12-04):

- Airwallex Spend, Org & Identity, Billing: 官方 Ashby 仍開, `source` 寫 `ashby`. Billing 是已封存 MCF 檔 (`MCF-2026-1304649`, `68`, `closed`, 到期 2026-10-01) 的再開, 新檔走 Ashby `9e064013-6286-4984-9541-7bd702286d64`, 不把封存檔搬回排序總表, 並在兩檔互相標註.
- Thunes Core: Greenhouse boards-api `7869355003` 仍開, `source` 寫 `greenhouse`.
- Wise Cards API 與 APAC Expansion: 官方 SmartRecruiters 仍開, `source` 寫 `direct`.
- YouTrip Staff (YouBiz) 與 Shield Backend: 官方 Workable 仍開, `source` 寫 `direct`.
- ByteDance Global Payment (`A25530`) 與 Payment Product and Solution (`A224815`): 官方 `joinbytedance.com` 仍開, `source` 寫 `direct`. 兩檔同一 Global Payment 團隊, 不是同一職缺.
- Flo Energy Backend: 官方 Rippling 仍開, `source` 寫 `direct`. 外部 aggregator 曾寫 2026-10-20 下架, 以官方頁為準.
- Sea Senior Product Engineer, Backend Focused: 官方 `career.sea.com` `J02195563` 仍開, `source` 寫 `direct`. 頁面 Entry Level 標籤與正文 `5` 年要求不符, 以正文為準.
- Tencent Cross-Border Payment Systems: LinkedIn 訪客 API 仍回全文; 官方 Workday `R107240` 作為申請連結, 但 CXS 當日 429, `source` 寫 `direct`.
- GovTech Senior Software Engineer, Singpass: 官方 Careers@Gov / Greenhouse `4002025201` 仍開, `source` 寫 `greenhouse`. 與庫內 Singpass Platform Engineering (`4007355201`, `63`) 不是同一職缺.
- foodpanda Senior Backend Software Engineer I: 官方 Delivery Hero SmartRecruiters 仍開, `source` 寫 `direct`.
- TikTok LBS Local Service: 官方 `lifeattiktok.com` `7503412653746899208` 仍開, `source` 寫 `direct`.
- Google Cloud GPU: 官方 Google Careers `91206930462057158` 仍開, `source` 寫 `direct`. 頁面同時會列出其他搜尋結果卡片, 評分以本職缺正文為準.
- PayerMax Global Payments 與 Rakuten Java / Spring SSE: 未確認獨立官方 ATS, `source` 寫 `direct`, 連結用 LinkedIn. 稍後複查遇到 429, 但稍早已取回全文且無下架用語, 視為仍開. Rakuten 可能相關的 Workday `1039727` 未核對為同一職缺, 不採用.

`分數相對乾跑有調整` (以官方 Essentials / Preferred 為準):

- Airwallex Org & Identity: `76` 調到 `70`, 因為官方 Essentials 含 IAM (SSO, MFA) 與實作 OAuth2 / OIDC / SAML, LinkedIn 摘錄沒寫到這層.
- Airwallex Billing: `66` 調到 `70`, 因為國際清算 / 結算或外匯在官方 Ashby 是 Preferred, 不是 Essential. 主要缺口仍是 Java 8 / NIO.
- Thunes Core: `80` 調到 `76`, 因為官方 looking-for 含 frontend / Vue 與 Full Stack Engineer, 不是單純加分.
- ByteDance Global Payment: `78` 調到 `80`, 因為官方最低要求明文接受錢包產品.

`注意`: ByteDance 兩檔與 TikTok LBS, 履歷前一份工作是 ByteDance (`TikTok PTE. LTD.`, 至 2026/08), 再任不進分數, 但必須先問政策. `Kubernetes` 只到部署層, foodpanda 與 Airwallex Spend 等檔若寫 deploying and managing, 不得主張叢集管理.

`新建檔的雇主`: Thunes, Wise, YouTrip, Shield, Flo Energy, Sea, Tencent, foodpanda, PayerMax 為庫內新公司; Airwallex, ByteDance, TikTok, GovTech, Rakuten, Google 為既有公司加檔.

## 2026-12-04 追加 (LinkedIn Lead Software Architect 職缺通知搜尋)

`選取方式`: 使用者分享 LinkedIn 已登入職缺通知搜尋頁 (關鍵字 `Lead Software Architect`, `geoId` `103804675` = 新加坡). 以 job-discover 的 LinkedIn 訪客 API 重現搜尋 (7 天與 30 天窗, 翻頁), 並強制取 `4498299618` 與 `4498119030` 全文, 去重後評分. 乾跑不建檔. 使用者其後指定把分數 `74` / `66` / `62` 的三檔以 job-analyze `只建檔評分` 模式寫入; GovTech 一檔低於慣例 `65` 建檔門檻, 屬指定入庫.

`來源與開放狀態` (2026-12-04 重抓, 三檔當日皆仍開放):

- TikTok Software Architect, Open Platform: LinkedIn 訪客 API 仍回全文, 無下架用語. 官方 `careers.tiktok.com` / `lifeattiktok.com` 當日未能以無頭方式對上同一編號, `source` 寫 `direct`, 原始連結用 LinkedIn `4491409656`.
- Open Government Products Lead Software Engineer (Technical Lead Manager), HealthTech: 官方 `careers.open.gov.sg` 職缺頁與職缺板仍列出, Recruitee offer `2602405`, Hybrid, 新加坡. `source` 寫 `direct` (Recruitee 不在 schema 列舉值內). LinkedIn `4465608628` 寫入 `job_post_id` 以便後續去重.
- GovTech Technical Lead, ECMP, BookingSG: 官方 Careers@Gov / Greenhouse `https://jobs.careers.gov.sg/jobs/greenhouse/4005036201` 仍開放, `source` 寫 `greenhouse`, `job_post_id` `4005036201`. LinkedIn `4489251978` 寫在檔內.

`新建檔`: 三檔皆為新公司或既有公司加檔. TikTok 與庫內 ByteDance 檔是同一集團, 履歷前一份是 ByteDance (`TikTok PTE. LTD.`, 至 2026/08), 再任不進分數, 但必須先問政策. OGP 是新公司資料夾, 與 GovTech 分開建檔 (不同雇主). GovTech BookingSG 與庫內 Singpass / MOE / TradeNet 等檔不同產品線, 分開建檔, 並內嵌缺口分析.

## 2026-12-04 追加 (RevenueCat SRE, Dynamite Jobs / Ashby)

`選取方式`: 使用者指定 Dynamite Jobs 遠端職缺, 以官方 Ashby 職缺頁與職缺板確認全文, 開放狀態與 APAC 遠端資格後, 以 job-analyze `只建檔評分` 模式寫入 `1` 檔. `source` 依官方 ATS 寫 `ashby`. 2026-12-04 職缺板上仍開放, 薪酬級距 `$230K • Offers Equity`, 地點 Remote (EMEA, Americas EST only, APAC).

## 2026-12-04 這批 (job-discover Gmail `Work/job` 建檔)

`選取方式`: 依 `.agents/skills/job-discover` 對 Gmail 標籤 `Work/job` 近 30 天信件做乾跑, 抽出職缺連結並解析追蹤轉向, 讀全文評分. 使用者核准把分數 `65` 以上且尚未入庫的 `5` 檔以 job-analyze `只建檔評分` 模式寫入. 全文於 2026-12-04 重抓, 五檔當日皆仍開放. 未寫入的 `50-64` 與收據 / 行銷信見該次乾跑回報, 本批不建檔.

`來源`: 五檔原始連結皆為 LinkedIn (Gmail 職缺通知), `source` 寫 `direct`. Apple G&A 另以 `jobs.apple.com` en-sg 詳情頁確認地點為新加坡 (職缺編號 `200673539-3278`).

`新建檔`: Grab Lead Backend (Grab For Business, LinkedIn `4496900796`) 與庫內已投的 FLIP Lead, 以及未投的 anti-abuse Lead, 是同職稱不同團隊, 分開建檔. Airwallex Engineering Lead, Lending (`4490884212`) 與 Engineering Lead, Lending Platform (`4490880475`) 職務描述本文除標題與編號外逐字相同, 依使用者核准兩檔都建, 並在檔內互相標成同一角色的兩個掛法. Google Pay Growth and Communications, 以及 Apple G&A Senior Backend / Integrations Lead, 為既有公司加檔; 後者與已封存的同團隊 Full Stack EM 不是同一職缺.

## 2026-11-27 這批 (Senior / Staff / EM)

`選取方式`: 不以單一排行榜的前 50 名當硬名單 (Singapore's Best Employers 2026 前段含航空, 食品, 教育, 多數沒有軟體職缺). 改以新加坡有工程組織的大型雇主為池: 銀行與支付, 全球科技, 區域超級 app, 半導體與 GovTech. 職稱限 Senior / Staff / Principal software engineer, Engineering Manager, 或等同的 Lead. 仲介代貼不收. 與庫內同一 URL 或同一職務的檔不另建.

`這批有建檔的雇主`: Google, Apple, Microsoft, Amazon, ByteDance, Grab, DBS, JPMorganChase, Citibank, Standard Chartered, Visa, Stripe, Airwallex, OKX, Binance, Adyen, GovTech, Monetary Authority of Singapore, Autodesk, Rakuten, Singapore Airlines, Motional, Coupang, Agoda, Databricks, Zscaler, Snowflake, NTT, Keysight, ST Engineering.

`公開 API 當日沒有可收的 Senior / Staff / EM 全文` (所以這 50 檔沒有它們): Meta (`metacareers.com` 仍對非瀏覽器回 400), Shopee / Sea (職缺站是前端殼, 無公開 JSON), OCBC, UOB, Singtel, NVIDIA, Goldman Sachs, HSBC, Morgan Stanley, SAP, Salesforce, PayPal (先前已查證新加坡無工程職缺). Amazon 新加坡當日沒有傳統 SDE, 只收到 `Sr Forward Deployed Engineer`.

`同公司多檔`: Airwallex 7, GovTech 5, Grab 3, OKX 3. 其餘多數一公司一到兩檔. 目標是 50 份職缺, 不是 50 家各一檔.

## 已完成的公司 (Covered)

| 公司 | 職缺數 | 資料來源 | 全文取得 |
| --- | --- | --- | --- |
| Airwallex | 8 | Ashby job board API + Built In + MCF API | 是 |
| JPMorganChase | 2 | Built In / 官網直取驗證 | 是 |
| Mastercard | 2 | Built In / 官網直取驗證 | 是 |
| Ambiq | 1 | Built In / 官網直取驗證 | 是 |
| OKX | 5 | Greenhouse board API (`boards-api.greenhouse.io/v1/boards/okx`) | 是 |
| Google | 7 | careers 搜尋頁與職缺頁直取; Geo Expansion Lead 經 `api.mycareersfuture.gov.sg/v2/jobs/<uuid>` | 是 |
| Stripe | 4 | stripe.com 職缺索引 + Greenhouse board API | 是 |
| OpenAI | 4 | Ashby job board API | 是 |
| Anthropic | 1 | Greenhouse board API | 是 |
| Squarepoint Capital | 1 | Greenhouse board API | 是 |
| Tower Research Capital | 1 | Greenhouse board API | 是 |
| Jump Trading | 2 | Greenhouse board API | 是 |
| DRW | 1 | Greenhouse board API | 是 |
| Thoughtworks | 1 | 使用者提供連結, 官網職缺頁直取驗證 | 是 |
| Apple | 4 | jobs.apple.com 職缺詳情頁直取 (搜尋 API 需授權, 詳情頁可 SSR 抓取) | 是 |
| Societe Generale | 1 | 使用者提供 MyCareersFuture 連結, 以 `api.mycareersfuture.gov.sg/v2/jobs/<uuid>` 取全文 | 是 |
| Red Hat | 1 | 使用者提供 LinkedIn 職缺全文, 未附連結 | 是 |
| Grab | 1 | 使用者提供 LinkedIn 職缺全文, 未附連結 | 是 |
| CarHarbor | 1 | 使用者人工貼入 JD 全文, `未附連結` | 是 (全文, 但雇主本身未經查證) |
| TSMC (台灣) | 14 | 使用者提供搜尋頁連結, 經瀏覽器自動化取得 `JobDetail` 全文 | 是 |
| Visa | 1 | 使用者貼入 LinkedIn 全文, 以 Workday CXS API (`visa.wd5.myworkdayjobs.com/wday/cxs/visa/Visa`) 反查職缺編號並比對全文 | 是 |

## 未完成的公司 (Not Covered)

### PayPal - `已查證, 新加坡目前沒有工程職缺`

PayPal 的對外職缺唯一來源是 Workday (`wd1.myworkdaysite.com/en-US/recruiting/paypal/jobs`).
以空白查詢取得的全站職缺總數為 `26 筆`, 其中新加坡僅 `1 筆`, 且為 `Sr Manager, Employee Relations` (人資職).

結論: PayPal 新加坡目前 `沒有` 任何 tech lead, architect 或 engineering manager 職缺可投.
PayPal 的國際總部雖設於新加坡, 但工程招募目前集中在美國 (San Jose, Austin) 與日本 (Tokyo).
建議做法是訂閱該 Workday 頁面的新加坡地點通知, 而非持續人工檢查.

### Microsoft - `2026-12-11 以雲端瀏覽器全量掃描新加坡, 已補齊`

Microsoft 的職缺站已從 `jobs.careers.microsoft.com` 遷移到 `apply.careers.microsoft.com`
(Eightfold 平台). 該站為純前端 SPA, 無頭抓取 (curl, WebFetch) 只拿到外殼; 後端 API 對未授權來源回傳
`Not authorized for PCSX`, 舊的 `gcsservices.careers.microsoft.com` API 已失效.

`可行管道 (2026-12-11 驗證)`: 以瀏覽器開啟 <https://apply.careers.microsoft.com/careers>, 在地點欄輸入 `Singapore`
(只帶網址參數 `lc=Singapore` 不會篩選). 單一職缺頁為 `apply.careers.microsoft.com/careers/job/<pid>`, 頁面直接顯示
job number, 刊登日, 遠端 / 出差, Profession 與完整 Qualifications, 不必登入. 官方頁沒有截止日, 寫的是至少開放 5 天, 補滿為止.

`2026-12-11 掃描結果`: 地點 `Singapore` 共 `77` 筆, 其中 `13` 筆實際在 Johor Bahru (不收). 新加坡 `64` 筆裡收 `7` 筆技術職:

- 新建 `5` 檔: [Service Engineer (CO+I EHS)](microsoft/service_engineer.co_i_ehs_platform.md) `72`, [Senior Cybersecurity Threat Hunter](microsoft/senior_cybersecurity_threat_hunter.dart.md) `30`, [Cybersecurity Infrastructure Engineer](microsoft/cybersecurity_infrastructure_engineer.dart.md) `22`, [Cybersecurity Incident Response Lead](microsoft/cybersecurity_incident_response_lead.dart.md) `15`, [Researcher (MSRA)](microsoft/researcher.msra_singapore.md) `12`.
- 既有 `2` 檔就地合併官方編號: Senior Software Engineer (`200064771`), Principal Software Engineer (`200064772`). 兩檔原本來自 MCF, MCF 版已過期, 官方頁仍開.

`未收的 57 筆`: 工程職系 (Software / Hardware / Research / Security Engineering) 下另有 `11` 筆資料中心設施類 (機電, 租賃電力 / 機械 / 土木 / 電信, 調試, 實體安全, 海纜投資, 以及實為關鍵設施電力冷卻主管的 Service Engineering Manager); 其餘 `46` 筆為銷售與技術銷售, 客戶成功 (CSA, ATS), 顧問, 專案 / 技術專案管理, 資料中心現場技術員, 技術支援升級, 以及營運, 人資, 財務等非技術職.

### Meta - `技術性阻擋, 已人工補入 9 檔`

`metacareers.com` 對非瀏覽器的請求一律回傳 HTTP 400, 個別職缺頁對外部抓取回傳 404.
無法取得新加坡職缺清單與職缺全文.

`已知可用的入口`: <https://www.metacareers.com/jobs?offices%5B0%5D=Singapore>

搜尋引擎索引顯示 Meta 新加坡確實有 `Software Engineer, Infrastructure`,
`Software Engineering Manager, Infrastructure`, `Production Engineering Manager` 等職缺,
但未經直接查證, 因此`不`在此建立 JD 檔案, 以免記錄未驗證的要求內容.

`2026-09-10 更新`: [Software Engineer, Principal](meta/software_engineer_principal.xf_apac_products.md)
(XF APAC Products, job id `1298625432375018`) 由人工貼入 JD 全文並附連結後建檔,
抓取管道的阻擋狀況不變. 其餘 Meta 新加坡職缺仍待人工開啟瀏覽器補齊.

`2026-09-10 第二次更新`: 再由人工貼入 `5 檔`全文建檔, 皆`未附原始連結`, 故 `url` 與 `job_post_id` 為 `null`:
[FDE, Enterprise AI (Senior)](archived/meta/forward_deployed_engineer_senior.enterprise_ai.md),
[FDE, Enterprise AI (Staff)](archived/meta/forward_deployed_engineer_staff.enterprise_ai.md),
[Software Engineer, Product](archived/meta/software_engineer_product.singapore.md),
[Business Support Engineer - AdTech](meta/business_support_engineer.adtech.md),
[Business Support Engineer - Meta Business Agents](meta/business_support_engineer.business_agents.md).
Meta 累計 `6 檔`. 抓取管道的阻擋狀況`仍然不變`, 全部 6 檔都是人工貼入.
另一個可用入口是 <https://www.metacareers.com/jobsearch/> (需人工在瀏覽器開啟).

`2026-09-10 第三次更新`: [Director, Compliance & Assurance](meta/director_compliance_assurance.regulatory_compliance_programs.md)
(Regulatory Compliance Programs, job id `1728142584963155`) 由人工貼入全文並附連結後建檔, Meta 累計 `7 檔`.
本次另試過三條繞道, `全部失敗`, 記錄以免重複嘗試: 帶完整瀏覽器標頭的 `curl` 仍回 HTTP 400;
鏡像站 `metacareers.dejobs.org` 的搜尋結果為 JS 渲染, 靜態抓取只得到空殼;
`WebSearch` 無法以 job id 反查職缺. 唯一可行的自動化路徑是`已渲染的瀏覽器`
(Claude 的 Chrome 擴充或 headless Chrome `--dump-dom`), 本次工作階段中該擴充未連線.

`2026-09-10 第四次更新`: 再由人工貼入 [Software Engineer, Infrastructure (Singapore)](archived/meta/software_engineer_infrastructure.singapore.md)
全文建檔, `未附原始連結`, 故 `url` 與 `job_post_id` 為 `null`. Meta 累計 `8 檔`.
該檔與既有的 Software Engineer, Product 為`同一份 generic req 的兩個方向`,
硬性要求八條中七條逐字相同, 差異僅在職責段; 未來比對 Meta 通用職缺時可據此直接判親緣.

`2026-09-10 第五次更新`: 再由人工貼入 [AI Data Center Development Manager](meta/ai_data_center_development_manager.data_center_strategy.md)
全文建檔, `未附原始連結`. Meta 累計 `9 檔`.
該檔的 JD 條列美國稅制與環境法規名詞 (`federal, state, and local tax structures`, `wetland delineation`),
但職缺掛在新加坡, 判定為`美國模板的地區複用`; 遇到 Meta 這類全球職缺時,
`職責文本的法域`與`職缺掛牌地點`可能不一致, 應在檔案中標註而非照單全收.

### Apple - `已補齊 (2026-09-02 追加)`

Apple 的職缺搜尋 API (`jobs.apple.com/api/v1/search`) 對外回 `401 User Unauthorized`,
搜尋頁本身也只吐出殼層; 但`職缺詳情頁是 server-rendered`, 可直接抓取全文.

因此做法是先以搜尋引擎索引取得 Role Number, 再直取
`https://jobs.apple.com/en-sg/details/<roleNumber>/<slug>` 解析頁內 JSON.

已建檔 4 檔. 另有 1 檔 `Software Engineering Manager, Apple Services Engineering`
(Role Number `200623624-3278`) 經查證`已下架`, 頁面顯示職缺不再開放, 故未建檔.

`注意`: 此法依賴搜尋引擎已索引該職缺, 無法保證涵蓋 Apple 新加坡的`全部`開放職缺.
若要完整清單, 仍需人工開啟 <https://jobs.apple.com/en-sg/search?location=singapore-SGP>.

### TSMC - `需瀏覽器自動化, 無頭抓取全站被擋`

`careers.tsmc.com` `整站`置於 Cloudflare bot check 之後: curl 與無頭 Chrome 對首頁, robots.txt,
sitemap.xml 與搜尋頁一律得到 `HTTP 403` 的 challenge 頁, WebFetch 同樣失敗.

`可用做法`: 以已登入的真實 Chrome 通過驗證後, 在該分頁的 same-origin context 內
`fetch('/en_US/careers/JobDetail?jobId=<id>')` 取回 server-rendered HTML 再解析.
職缺清單頁的每個標題連結都帶 `jobId`, 因此先從搜尋頁取 id 清單, 再逐一取全文即可.

`本次篩選條件`: TSMC Group + Location `Taiwan` + Job Category `Information Technology`
+ Job Type `Manager / Executive`, 共 `14 筆` (兩頁, 每頁 10 筆).

`注意`: 該職類過濾`會混入非 IT 職缺` — 例如 `Loss Prevention Manager` 實為實體資產保全,
與軟體工程零交集. 以 `Information Technology` 過濾出的清單需人工複核.

### MyCareersFuture - `已驗證可用的抓取管道`

`mycareersfuture.gov.sg` 的職缺頁是純前端 SPA, 直接抓 HTML 只會拿到殼層.
但其後端 API `https://api.mycareersfuture.gov.sg/v2/jobs/<uuid>` `無須授權即可取得完整 JSON`,
uuid 即職缺網址結尾的 32 碼十六進位字串.

該 JSON 比網頁多出可用欄位: `salary` (公開薪幅), `minimumYearsExperience`, `positionLevels`,
`metadata.expiryDate` (截止日), `metadata.jobPostId`, `skills` (系統標記的技能標籤), `address`.
`這是目前所有來源中資訊密度最高的一個`, 且涵蓋所有在新加坡合法招募的雇主 (含銀行與非科技業).

`已知落差`: Airwallex 的 Ashby job board `未刊登` Billing 團隊的兩檔職缺, 需靠 MCF 才看得到;
反之 MCF 也未涵蓋 Airwallex 全部職缺. `兩個來源必須並用`, 單靠任一邊都會漏.
另外 MCF 上同一雇主可能以 `不同職級掛出內文完全相同的職缺`, 比對時應以 `description` 字串相等直接判重.

`建議`: 後續蒐集應優先走 MCF, 再以公司官方 job board 補齊 MCF 未刊登的職缺.

### Visa - `Workday CXS API 可直取, 無須授權`

使用者貼入的是 LinkedIn 版本 (`Responses managed off LinkedIn`, 無 apply 連結),
但 Visa 的實際投遞管道是 Workday, 且其 `CXS API` 無須授權即可用:

- 搜尋: `POST https://visa.wd5.myworkdayjobs.com/wday/cxs/visa/Visa/jobs`,
  body 為 `{"appliedFacets":{},"limit":20,"offset":0,"searchText":"<關鍵字>"}`,
  回傳含 `externalPath` 與 `bulletFields` (即 `REF` 職缺編號).
- 全文: `GET https://visa.wd5.myworkdayjobs.com/wday/cxs/visa/Visa<externalPath>`,
  回傳 `jobPostingInfo`, 欄位比網頁多出 `startDate` (實際掛出日), `jobReqId`, `remoteType`,
  `jobRequisitionLocation` (含辦公室, 本檔為 `Singapore, SingPost`).

`可複用性`: 這是 Workday 的通用路徑格式 (`/wday/cxs/<tenant>/<site>/jobs`),
先前判定`技術性阻擋`的 PayPal 同樣走 Workday, 未來應以此法重試而非人工檢查.

`本次查得的新加坡 Visa 工程職缺`: 除本檔外另有 `Staff Software Engineer (AI Engineer)`
(`REF084670W`, API 顯示 13 天前掛出), `尚未建檔`.

## 觀察 (Observations)

- 新加坡的 `tech lead / architect / engineering manager` 供給, 目前集中在
  `金融科技 (Airwallex)` 與 `加密貨幣 (OKX)` 兩個產業, 兩者合計提供了本輪十檔中的十檔高分職缺.
- `AI 原生公司 (OpenAI, Anthropic)` 在新加坡的職缺以 `業務與客戶交付` 為主,
  幾乎沒有內部工程職缺, 代表其新加坡站尚未建立工程組織.
- `量化交易公司` 的新加坡職缺高度集中在 quant 與 C++ 低延遲, 對非 C++ 背景者實質封閉,
  唯一入口是基礎設施支援與平台維運.
- `TSMC 台灣 14 檔是本庫第一組非新加坡職缺`, 收錄時的地點前提與其餘檔案不同, 見
  [README.md](README.md) 的 `台灣職缺的地點前提` 一節.
- TSMC 的 `Manager / Executive` 職類中, 真正屬於軟體工程領導軌道的只有 `IT DevOps Manager`
  與 `Solutions Architect` 兩檔; 其餘多為`領域專業職` (資安本業, HR/財會產品, 半導體設備),
  缺口屬領域資格而非工具層, 無法以工程經驗替代.

## 2026-12-06 追加 Google 與 Squarepoint Capital (資深 / Lead, 新加坡)

`選取方式`: 使用者點名 Google 資深工程師職缺與 Squarepoint Capital 資深 / Lead 職缺, 並要求分 `infra` 與 `business` 兩軌. 本輪依使用者例外指示, 凡分數 `50` 以上都建檔 (一般規則為 `65` 以上), 分軌寫在 JD 本文的 `基本資訊` 表 `分軌 (Track)` 列, 不新增 front matter 欄位.

`來源`: Google Careers 官方搜尋頁 (`location=Singapore`, 多組關鍵字與 `target_level=ADVANCED`, 共約 `130` 個新加坡職缺) 與各職缺頁全文; Squarepoint Greenhouse board API `squarepointcapital` (`87` 筆, 其中含新加坡的技術職缺 約 `25` 筆).

`結果`: 新增 `5` 檔: Google `3` (Staff Consumer Payments Growth `78` business, Cloud Networking `64` infra, Android Trust `55` infra), Squarepoint `2` (Platform Compute Specialist `55` infra, ICF Python `52` infra). Squarepoint 的新加坡技術職缺幾乎沒有 Senior / Lead 職稱 (多為 Software Developer / Specialist, `4-6` 年), 沒有 business 軌分數 `50` 以上者.

`重複略過`: Google Cloud GPU (`91206930462057158`), Google Pay Growth and Communications, Ask Maps Geo, Wallet Digital Identity EM 已在庫內; Squarepoint Trading Infrastructure Support Lead (`7709566`) 已封存在 `archived/squarepoint/`.

`未建檔 (分數 50 以下或職級不符)`: Google Staff ML TPU Workload Optimization (ML infra, 約 `35`), Staff Information Security Engineer (約 `20`), Technical Lead Manager Applied AI DeepMind (約 `30`), Staff Research Engineer Applied AI DeepMind (約 `25`), Engineering Manager Android DAX (約 `40`); Software Engineer III Payments Growth / Full Stack (Google Pay 卡 token) 與 Software Engineer Finance and Growth Platform 因最低年資只要 `2` 年, 職級低於履歷. Squarepoint Data Reliability (`8092644`), Platform Application Specialist (`6212084`), Risk Reliability (`5384579`) 約 `50-52` 但為 `4+` 年中階職稱, 未建檔; Data Platform / Core Data / Data Products 為 Python 或 kdb+ 資料開發 (約 `40-48`); ICF C++ / Rust, Risk Technology 要求 C++ (約 `25-35`); Platform Storage, Sr InfoSec Engineer 領域不符.

`日期注意`: Google 職缺頁不顯示發佈日期. Squarepoint Greenhouse 的 first_published 多為 2023-2025, updated_at 為 2026-10-28 全站整批更新; 官網列表仍在顯示, 視為常設職缺, 未以 30 天規則剔除, 兩檔 JD 內已註明.

## 2026-12-06 追加 Google 台灣職缺, 並核對新加坡 Google 職缺是否仍開

`選取方式`: 使用者要求把 Google 職缺依台灣與新加坡分開核對. 台灣搜尋官方 Careers (`location=Taiwan` / `Taipei` / `Banqiao` / `New Taipei`), 針對 Senior SWE, Staff SWE, 資深 SRE, TLM / EM. 分數 `50` 以上建檔, 分軌寫在 `基本資訊` 的 `分軌 (Track)` 列. 庫內原本沒有 Google 台灣檔.

`來源`: Google Careers 官方搜尋頁與職缺頁全文. 台灣相關結果約 `50` 筆, 其中資深軟體 / 工程管理約 `10` 筆需讀全文; 其餘為硬體, RTL, 銷售, 實習, 供應鏈或職級過低的 Software Engineer II / III.

`結果`: 新增台灣 `2` 檔, 皆為 `infra`, 地點台北, 需從新加坡搬遷 (分數不因地點折抵, 搬遷寫在對位敘事): Senior Software Engineer, Cloud AI/ML Infrastructure (`120081008824328902`, `58`); Senior Software Engineering Manager, GKE APAC (`103016038605431494`, `52`). 台灣沒有分數 `50` 以上的 `business` 軌職缺, 也沒有資深 SRE.

`新加坡核對 (2026-12-06)`: Cloud GPU (`91206930462057158`), Google Pay Growth and Communications (官方頁 `83852637560021702`), Staff Consumer Payments Growth (`108547211305853638`), Cloud Networking (`124775266344936134`), Android Trust (`100581706976633542`) 官方頁仍開 (`200`). Ask Maps Geo (MCF-2026-1615949) 與 Wallet Digital Identity EM (MCF-2026-2015587) 在 MyCareersFuture 均為 Closed (分別到期 2026-12-03 與 2026-11-27), 官方 Google Careers 已搜不到對應工程職缺, 已標 `closed` 並移入 `archived/google/`. 檔數加減後仍為 `116`.

`台灣未建檔 (分數 50 以下或職級 / 領域不符)`: Software Engineering Manager, Cloud Diagnostics (硬體診斷為硬性要求); Software Engineering Manager, Embedded Software; Software Engineering Manager, Pixel Storage UFS; Software Engineering Manager, Server System, Cloud Platforms Infrastructure; Staff Software Engineer, BMC Software; Director, Platforms System Development Site Lead (Director 職級跨度); Software Engineer, XR Platform Automation Infra (3 年嵌入式作業系統為硬性缺口); Software Engineer, Android Laptops and Tablets Camera (2 年 Android 開發為硬性缺口); Software Engineer III, AI Infrastructure / Networking / Emergent AI Infrastructure (最低年資 2 年, 職級低於履歷); Manager, AI and Infrastructure Strategic Initiatives (供應鏈 / 策略營運, 不是工程職).

## 2026-12-06 追加 Squarepoint Capital 新加坡九檔核對 (使用者提供 Greenhouse id)

`選取方式`: 使用者提供九個新加坡職缺 (loc=14634), 要求逐檔說明與評分. 分數 `50` 以上且庫內尚無檔者建檔; 已封存的 Trading Infrastructure Support Lead (`7709566`) 經 Greenhouse 單筆 API 確認仍開, 移回 `squarepoint_capital/`.

`來源`: Greenhouse board API `boards-api.greenhouse.io/v1/boards/squarepointcapital/jobs/<id>`, 九筆皆 `200`.

`結果`: 新增 `3` 檔: Trading Infrastructure Support (`6420505`, `54`, infra), Risk Reliability (`5384579`, `53`, infra), Data Reliability (`8092644`, `51`, infra). 移回 Support Lead (`7709566`, `65`, infra). 檔數由 `116` 增為 `120`.

`未建檔 (分數 50 以下)`: Data Platform (`8092777`, `46`, 強 Python 為必須); Data Products and Services (`4346989`, `44`, Python 與全端 web); Core Data (`1468761`, `40`, Python 或 kdb+/q); Trading Application Support (`2167156`, `36`, 交易流支援與 FIX 為必須); Risk Technology (`6212106`, `28`, `4+` 年 C++ Linux 開發為必須).

## 2026-12-06 依新 Python 評分規則重評

`規則`: 通用 Python 硬性要求 (如 `strong Python`, `Python development experience`, `3+ years Python`) 算命中; 敘事仍只寫腳本與簡單功能測試, 不得寫成生產主力. 特定函式庫或專門用法才算缺口 (pandas / NumPy, Django / FastAPI, 高效能或優化 Python, ML 函式庫). C++ 仍是硬缺口. 規則已寫入 job-discover Profile Hard Rules, job-analyze Scoring, 以及 jd/README 分數的意義.

`Squarepoint 新加坡九檔 + ICF Python (4906785)`: Data Reliability `51`→`70`; Risk Reliability `53`→`67`; Data Platform 新檔 `68` (原報告 `46`); Core Data 新檔 `66` (原報告 `40`, `Python and/or kdb+/q` 由通用 Python 滿足); Data Products and Services 新檔 `60` (原報告 `44`, web / 全端仍是缺口). 不變: TIS Lead `65`, TIS IC `54`, ICF Python `52` (`high-performance Python` 視為專門用法), Trading Application Support `36` (FIX), Risk Technology `28` (C++).

`庫內其他因通用 Python 而壓分、本次重評`: Motional Data Platform `74`→`78`; Jump Trading SSE (仍開, 已從封存移回) `45`→`66` (`C++ or Python` 或條件); Keysight Senior R&D AI SDE `54`→`58` (MCF 狀態 Re-open, expiry 改為 2027-01-03); Rakuten Principal Engineering Manager `56`→`58` (`Python and/or TypeScript`). 未改分的例子: Motional Principal Data & ML Systems (科學計算函式庫與 binding), Visa Staff (pandas / NumPy 為加分專門用法), Snowflake AI/ML Architect (LangChain / pandas / PyTorch), Coupang Staff Infra (Java 與 Python 專家級含並行與記憶體, 視為優化用法), Zscaler Staff (Rust 仍是並列硬缺口), RevenueCat SRE (GIL / PyO3 為加分).

`檔數`: 新建 Squarepoint `3` 檔, 移回 Jump Trading `1` 檔, 由 `120` 增為 `124`.

## 2026-12-06 依定稿語言評分規則重評

`規則`: 履歷已列的語言完整給分; 通用 Python 要求算命中, 高效能或優化 Python 只給 `50%`, 具名函式庫或框架仍是缺口. 履歷未列的語言, 只要 JD 沒設為硬性限制也沒綁定特定領域或用法, 給 `80%` 覆蓋; 只列在加分項同樣 `80%`; 量化或交易公司 (Squarepoint, Jump, Optiver, Citadel, HRT 等) 的加分項 C++ 或 Rust 給 `60%`. 硬性門檻 (`4+ years C++`) 與綁定領域或用法 (低延遲 C++, kdb+/q, 具名函式庫或框架) 仍是缺口; Kubernetes 與 Terraform 維持 deploy-only. 只改評分, 不改敘事. 規則已寫入 job-analyze Scoring (取代 `e69636d` 的列與 Python 列), job-discover Profile Hard Rules 與 Common Mistakes, 以及 jd/README 分數的意義.

`判讀 (需 Shuk 確認)`: `strong` / `expert` / `精通` 層級的必要項, 以及語言是職稱或唯一必要項, 視同硬性限制; 高效能 Python 的 `partial` 取 `50%`. 每條語言條目的原扣分是估計值, 回補 = 估計扣分 × 覆蓋比例, 四捨五入.

`改分 (21 檔, 新分數)`: 開放中 13 檔: Airwallex Global Payments `84`→`85`; Cettire `78`→`80`; NUS AICET `80`→`81`; Coupang Staff Infra `78`→`79`; Longbridge `74`→`75`; Flo Energy `74`→`75`; RevenueCat SRE `72`→`74`; Meta Business Agents `70`→`73`; Meta AdTech `68`→`71`; Squarepoint ICF Python `52`→`62`; Squarepoint Data Products `60`→`61`; Databricks Sr. Staff FDE `58`→`61`; TSMC AI HPC `56`→`58`. 已封存 8 檔 (只改分數, 不重開): Apple Senior SRE `85`→`87` (frontmatter 原為 `80`, 與內文 `85` 不一致, 已對齊); Mastercard Senior AI `80`→`82`; Meta SWE Infrastructure `80`→`82`; Apple EPM `74`→`75`; Apple Full Stack EM `70`→`72`; Meta SWE Product `68`→`70`; OpenAI FDE `66`→`68`; OKX Operations Automation 僅把 frontmatter `76` 對齊內文 `79`.

`檢視後不變`: 硬性門檻或綁定領域: Squarepoint Risk Technology (`4+ years C++`) `28`, Jump SRE (`C++ 專家級`) `40`, Tower (`10+` 年 C++) `40`, DRW `25`, SG FIC (`C` 為唯一必要項) `35`, ST Engineering (`6` 年 C/C++) `32`, CarHarbor (`TypeScript` 強生產經驗) `70`, Thoughtworks (`NodeJS` 職稱) `76`, Zscaler (`Go, Rust, Python` 並列精通) `66`, Visa Staff / Snowflake / Motional Principal (具名 ML 函式庫), Thunes (Perl 在履歷, 但 Mojolicious 是具名框架), Shopify / Workato (Rails). 或條件已命中, 本來就沒扣分: Apple ML EM, Airwallex ML Platform, Agoda, ByteDance AML / SRE, Squarepoint Platform Compute / Core Data / Data Platform, Jump SSE, Microsoft 兩檔, Rakuten PEM.

`Squarepoint 未建檔的兩檔`: ICF C++ (`4992227`, `Strong proficiency in C++` 加 `5+` 年, 新加坡在地點內) 與 ICF Rust (`5986280`, 以 C++ 熟練為前提, Rust 經驗非必要) 依定稿規則仍是硬性前提, 估分遠低於 `50`, 不建檔.

`檔數`: 無新增或移動檔案, 仍為 `124`.

## 2026-12-07 依 Shuk 兩項判讀修訂語言評分並重評

`規則修訂`: (a) `strong` / `expert` / `精通`, 以及語言出現在職稱裡, 都不算硬性限制; 履歷未列的語言仍給 `80%` (交易公司加分項 C++ / Rust 給 `60%`). 只有明示門檻 (如 `4+ years C++`) 或綁定特定領域或用法 (低延遲 C++, kdb+/q, 具名函式庫或框架) 才是硬性缺口. (b) 高效能或優化 Python 的部分覆蓋由 `50%` 改為 `60%`. Kubernetes 與 Terraform 維持 deploy-only. 只改評分, 不改敘事. 規則已寫入 job-analyze Scoring, job-discover Profile Hard Rules 與 Common Mistakes, 以及 jd/README 語言評分.

`改分 (6 檔)`: Squarepoint ICF Python `62`→`64` (高效能 Python `50%`→`60%`); Zscaler Staff SDE `66`→`72` (`strong proficiency` 的 Rust 給 `80%`). 已封存只改分數、不重開: Thoughtworks Lead Developer (NodeJS) `76`→`80` (職稱裡的 Node.js 履歷有列, 完整給分); CarHarbor Technical Lead `70`→`78` (TypeScript 強生產經驗給 `80%`); Jump Trading SRE `40`→`66` (C++ 專家級無年資門檻, 給 `80%`); Societe Generale FIC Automated Trading `35`→`52` (`Solid experience with C` 給 `80%`, 低延遲並行與 FIC 領域仍是缺口).

`未改分但檢視過`: Coupang Staff Infra 與 RevenueCat SRE 的優化 Python 由 `50%` 改套 `60%`, 回補量不足 1 分, 整數分數不變. Squarepoint Risk Technology (`4+ years C++` 明示門檻) 仍為 `28`; Trading Application Support 語言 (Bash 與 Python 或 Perl) 履歷已列, 分數仍為 `36`, 主缺口是 FIX 與交易流支援. Tower (`10+` 年 C++), DRW (`5+` 年且極嚴格延遲), ST Engineering (`6` 年 C/C++) 維持明示門檻, 不變.

`新建 2 檔 (Squarepoint 50+ 才建檔)`: ICF C++ (`4992227`) `68`, `strong proficiency in C++` 無年資門檻, 給 `80%`, 分軌 `infra`; ICF Rust (`5986280`) `62`, C++ 前提給 `80%`, 加分項 Rust 給 `60%`, Kubernetes 生產微服務只到部署, 分軌 `infra`. 兩檔新加坡都在地點內, Greenhouse 2026-12-07 仍回 `200`.

`檔數`: 由 `124` 增為 `126`.

## 2026-12-07 Google 職缺批次 (Shuk 貼入 22 個官方職缺連結)

`來源`: Shuk 貼入 26 條 Google Careers 連結 (含查詢字串與重複), 以職缺編號去重得 `22` 筆. 全部以官方 Google Careers 詳情頁取得全文 (HTTP 200, 有 Apply 按鈕, 無下架用語), 地點與級別取自頁首. 新加坡 `17` 筆, 台北 `5` 筆 (另 TSE Infrastructure 可選新加坡, 班加羅爾, 彰化).

`規則`: 依 2026-12-07 修訂後的語言評分 (commit `bbd9a66`) 評分, 履歷未列的 C++ 給 `80%`, Python 為腳本層級; Kubernetes 與 Terraform 僅部署使用. 級別桶只顯示 `Mid` 或 `Advanced`, Senior 職稱也顯示 `Mid`, 不能單看標籤; SWE III 與最低年資 `2` 年的職缺另標可能降級. TSE, CSE, FDE, Customer Engineer, Data and Analytics Lead 另標客戶面向 / 技術支援職系.

`庫內既有 5 檔`: Cloud GPU `68`→`70` (官方頁全文比原檔精簡版多出 Master's, `5` 年資料結構與演算法, `1` 年技術領導, 普通話, 以及 `3` 年測試 / 上線與 `1` 年設計的最低資格, 全數重寫任職要求, `created` 不變); Cloud Networking `64`, GKE APAC `52`, Consumer Payments Growth `78` 內容與官方頁一致, 不改; Google Pay Growth and Communications `76` 內容一致, 只把 `job_post_id` 與原始連結由 LinkedIn `4478419418` 改為官方 `83852637560021702` (LinkedIn 編號保留在基本資訊).

`新建 11 檔 (50 分以上)`: SWE III Payments Growth `74`; Finance and Growth Platform `72`; SWE III Emergent AI Infrastructure `72` (台北); Google Ads `70`; SWE III Full Stack `66`; CSE Infrastructure `58`; TSE Infrastructure `56`; Cloud Diagnostics Manager `54` (台北); FDE Manager Applied AI `54`; TSE Cloud Billing `54`; FDE GenAI `52`. 50-64 分的 `6` 檔附缺口分析.

`未建檔 (低於 50)`: Staff SWE BMC Software `18` (最低資格 `8` 年嵌入式或 Linux 驅動, 領域硬缺口); Staff Information Security Engineer, Product Security `34` (`8` 年資安工程, 威脅建模); AI Customer Engineer `32` (`10` 年客戶面向雲原生架構, 搜尋系統, RAG); Data and Analytics Lead, Professional Services `40` (`8` 年客戶端 Web 技術, 專業服務); Staff Partner FDE GenAI `46` (RAG, 客戶上線, 技術探索, Staff 級); AI Outcome Customer Engineer `46` (`5` 年客戶面向雲原生架構).

`檔數`: 由 `126` 增為 `137`.

## 2026-12-07 Airwallex Engineering / Singapore / Full time 全量 (Shuk 貼入 careers.airwallex.com 篩選第 4 頁)

`來源與篩選`: careers.airwallex.com 由官方 Ashby 看板 `airwallex` 提供資料, 以公開 posting API `https://api.ashbyhq.com/posting-api/job-board/airwallex?includeCompensation=true` 取回全部 `521` 筆, 篩 `department = Engineering`, `location` 含 Singapore, `employmentType = FullTime`, 得 `50` 筆 (主要地點皆為 Singapore, 無僅次要地點含新加坡者). 全文取自 posting API 的 `descriptionPlain` 與官方 `jobUrl`, `posted` 取 `publishedAt`. 另有 `2` 筆職稱含 engineer 但部門不是 Engineering (Product 的 Senior AI Engineer (Risk & Payments), Merchant Services 的 Senior Manager Solution Engineering), 不屬這個篩選, 未建檔.

`規則`: 依 2026-12-07 修訂後的語言評分 (commit `bbd9a66`); Kubernetes 與 Terraform 僅部署使用; 使用者要求全量, 不套 `65` 分門檻, 低分檔也建檔 (`50` 以下者不附缺口分析, 但保留不符合與風險與紅旗). 級別以職稱與最低年資判斷.

`庫內既有 11 檔, 重用不改`: SSE Global Payments `85`, Senior Backend Spend `80`, Senior Backend Billing `70`, Senior Backend Org & Identity `70`, ML Platform `55`, Lead AI Engineer `62`, Staff AI Engineer `74`, Engineering Lead Lending `77`, Engineering Lead Lending Platform `77`, EM Issuing Platform `74` (已投), 以及已封存的 EM Org & Identity (`archived/airwallex/engineering_manager.iam_account_infrastructure.md`, `70`, 職缺 `65c33a72` 仍在列, 檔留在封存區). 以年資數字比對, 官方文字沒有變動. 沒有改任何 `status`.

`庫內既有但這次篩選沒有的 Airwallex 檔`: Engineering Lead Billing (MCF `MCF-2026-2009217`, `79`), Staff Software Engineer Infrastructure (MCF, `78`), Senior Software Engineer Infrastructure (MCF, `70`), Senior Software Engineer DevOps (MCF, `68`) 這四檔只在 MyCareersFuture 出現, Ashby 的 Engineering / Singapore 沒有對應職缺 (Ashby 的 Infrastructure 是另外兩個 Cloud Platform 與 Cloud & Security 職缺); 已封存的 Engineering Lead Data & AI Infrastructure (`85`, `rejected`), Engineering Manager Financial Platform (`72`), Engineering Director Global Treasury (`55`, `closed`), 以及其他封存檔也不在這次篩選內. 只回報, 不封存.

`編號重用`: Ashby `45b65dc1` 先前是 Engineering Lead, Financial Platform (封存檔 `engineering_lead.financial_platform.md`, `73`), 現在標題是 Senior Software Engineer - Financial Platform, 且會計知識由硬性降為 Preferred. 新檔 `senior_software_engineer.financial_platform.md` 以現職稱建 (`84`), 舊封存檔不動.

`新建 39 檔`: 分數 `84` Senior SWE Financial Platform 與 SWE II Financial Platform (同文字, SWE II 為低職級); `80` Senior SWE Growth, Senior SWE Lending, Senior SWE Lending Platform; `78` Staff SWE Spend, Staff SWE Lending, Staff SWE Lending Platform; `76` SWE Developer Experience; `75` Engineering Lead / Manager KYC; `74` Senior SWE Regulatory Reporting; `72` SWE Backend Billing, SWE Risk, Senior SWE Infrastructure (Cloud Platform); `70` Senior SWE Risk; `68` Staff SWE Risk; `66` Sr EM Issuing Platform, Staff Data Platform Engineer Knowledge Platform; `62` Senior AI Engineer; `58` Staff SWE Backend Billing, Senior SWE Ecosystem, SWE Ecosystem; `56` Senior SWE Infra (Cloud & Security); `52` Engineering Director 與 Head of Engineering, Payments Platform, Senior Data Engineer 與 Senior Data Platform Engineer Knowledge Platform; `46` Senior DE Customer Data Platform; `45` Engineering Lead Full Stack Growth, Engineering Director Org & Identity; `40` Staff DE Customer Data Platform, Senior Salesforce Engineer; `38` Senior Frontend Growth; `35` Senior Billing Frontend; `25` 兩個 iOS 職缺; `15` Staff Data Scientist, Staff Product Security Engineer; `12` Staff Corporate Security Engineer. 附缺口分析 `9` 檔 (`50-64` 區間).

`雙胞胎職缺`: Lending 與 Lending Platform 的 Senior 與 Staff 各兩檔文字近乎相同, Director 與 Head of Engineering Payments Platform 文字相同, Ecosystem Senior 與 SWE 只差年資, Financial Platform SSE 與 SWE II 文字相同, Customer Data Platform Senior 與 Staff 只差年資. 分開建檔但提醒不要並投.

`檔數`: 由 `137` 增為 `176`.

## 2026-12-07 公司職缺站掃描: Grasshopper, GIC, Temasek, Wintermute, GSR, Presto Labs, Amber Group, foodpanda, Shopify, Singapore Airlines, GovTech, Grab

`來源與管道`: GIC 與 Temasek 與 Singapore Airlines 為 SuccessFactors, 無公開 JSON, 以搜尋列表頁 (`startrow` 翻頁) 取連結再抓詳情頁 (GIC `159` 筆全站, Temasek `64` 筆, SIA `77` 筆). Wintermute 為 Lever `wintermute-trading` (`21` 筆), GSR 為 Greenhouse `gsrmarkets` (`8` 筆), Presto Labs 為 Lever `prestolabs` (`2` 筆), Amber Group 為 Lever `ambergroup` (`3` 筆). foodpanda 與 Grab 為 SmartRecruiters `DeliveryHero` (新加坡 `56`, 台灣 `3`) 與 `Grab` (新加坡與台灣 `106`). GovTech 為 Greenhouse `govtech` (`268` 筆). Shopify 為自建站, 列表頁 `110` 筆, 以 `Remote - Singapore` 與 APAC 標示篩選. Grasshopper 為自建 WordPress 站, 技術職缺頁 `/job/technology/` 目前沒有任何職缺 (交易頁只有 Portfolio Manager 與交易員). Temasek 的 `www.temasek.com.sg` 與 `careers.temasek.com.sg` 對非瀏覽器回 `403` (Akamai), 改用 `jobs.temasek.com.sg` 可讀.

`規則`: 依 2026-12-07 修訂後的語言評分; Kubernetes 與 Terraform 僅部署使用. 使用者要求全部保留的工程職缺都建檔, 不套 `65` 分門檻, 低於 `65` 者內嵌缺口分析. 保留範圍為軟體, 基礎設施, SRE, 資料平台工程的經驗級職缺 (含 EM). 略過量化研究與交易, 實習與新鮮人, 資安工程, 資料科學與 ML, 客戶面向, 產品與專案管理.

`未建檔 (無新加坡或台灣工程職缺)`: GSR (`8` 筆, SRE Team Lead 與 Quant Developer 與 InfoSec Lead 只在倫敦, 新加坡只有交易與營運職), Presto Labs (只有韓國的 Quantitative Developer 與 Researcher), Amber Group (Lever 只有香港與一個新加坡 Quant Intern, 官網工程職缺在香港), Grasshopper (技術頁無職缺), Shopify (新加坡 / APAC 遠端工程職缺只有庫內既有的 Senior SWE Payments APAC, 其餘是業務與 Solution Engineer).

`Wintermute`: 新加坡工程職缺只有 Infrastructure Engineer (London / Singapore), 建檔 `40`. 其他工程職缺 (C++ Quant Developer, Core Developer Python, Full Stack 等) 只在倫敦.

`GIC`: 新加坡 `129` 筆, 保留 `24` 筆 Technology Group 軟體, 平台, SRE, 資料, 資料庫, 中介軟體職缺, 全數建檔. 略過資安工程, 網路, Windows 與端點, 合規與風險, 量化與投資職.

`Temasek`: 新加坡科技職缺保留 `4` 筆建檔 (Full Stack Agentic AI Engineer, Full-Stack Agentic AI Engineering Lead, Agentic AI Platform Lead, AI Data Engineer Semantic Layer). `Vice President, Architecture & Engineering Operations` (`1379003657`) 頁面標題與內文不一致, 內文是網路安全 AI 分析職, 不建檔. Enterprise Architect 為 12 個月合約, 略過.

`Singapore Airlines`: 保留 `5` 筆建檔 (Lead Engineer Cloud Platform, Lead Data Engineer, Application Developer AOS, DevOps Engineer, Senior Systems Engineer Middleware). Senior Software Engineer eOps 頁面標示 `this position has been filled`, 不建檔. 既有 Lead Software Engineer AIOps and Resilience 沿用原檔.

`GovTech`: Greenhouse `268` 筆, 工程類標題 `108` 筆. 略過 `18` 筆未標 Senior 的 Software Engineer 與 Data Engineer (非經驗級), 沿用既有 `6` 檔 (Singpass Senior SWE, Singpass Platform, BookingSG Technical Lead, EM Cloud Programme, Principal Platform Infrastructure Engineer, MOE Staff / Principal), 新建 `84` 檔. 另略過資安工程, 設計, 專案與產品管理, 資料科學. RSAF 的 Assistant Director EM 原文要求最低 Singapore PR. 同機構多檔文字相近 (如 Developer Productivity & Services Programme 三檔, Elections Department, SEAB, NEA Meteorological, AI Programme 兩檔), 分開建檔, 不建議並投.

`foodpanda`: 新加坡 `56` 筆, 工程 `4` 檔新建 (Senior AI Engineer, Senior Fullstack SWE I, Senior Engineering Manager Logistics, Principal Backend SWE), 既有 Senior Backend SWE I 沿用. iOS Software Engineer II 兩筆為行動端 SWE II, 略過. 台灣 `3` 筆都是業務職.

`Grab`: SmartRecruiters 新加坡 `106` 筆, 台灣 `0` 筆. 既有 `7` 檔沿用 (FLIP `744000147831203`, Grab For Business `744000164738789`, Anti Abuse `744000163090449`, Demand Experiences `744000157760999`, FundsCore Recon `744000162024008`, Security SEM `744000160142925`, Transaction Platform SEM II `744000164973154`), 新建 `15` 檔. 略過 ML 工程與資料科學, 紅隊資安, 實習.

`新建檔`: GovTech `84`, GIC `24`, Grab `15`, Singapore Airlines `5`, foodpanda `4`, Temasek `4`, Wintermute `1`, 共 `137` 檔. 所有新檔 `status: not_applied`, 沒有改動任何既有檔案的 `status`.

`評分方法`: 以職級基準分 (IC `84`, Lead `82`, Staff / Principal `80`, 架構師 `76`, 管理職 `74` (GovTech Assistant Director 級 `66`), Director 以上 `58`) 扣除具名工具, 領域, 前端, 行動端, 基礎設施深度與舉證缺口, 再人工覆核特例 (Wintermute, GIC Database Engineer, Grab Principal Infrastructure, Temasek Semantic Layer 等). GovTech 同時扣公共部門領域缺口與 Staff 級舉證缺口, 與庫內既有 GovTech 檔 (`53-72`) 對齊.

`檔數`: 非封存檔共 `315` 檔.

## 2026-12-07 量化自營交易與避險基金 (新加坡 / 台灣) 掃描

`範圍`: Jane Street, Citadel Securities, Optiver, IMC, Jump Trading, Tower Research Capital, Hudson River Trading, DRW, Flow Traders, Virtu Financial, Citadel, Millennium, Point72, Balyasny, QRT, WorldQuant. 新加坡與台灣的經驗級軟體 / 基礎設施 / SRE / 資料平台 / 交易基礎設施工程職缺, 每個保留的職缺都建檔, 不設分數門檻, 低於 `65` 的檔含缺口分析.

`來源`: Greenhouse board API (Jane Street `janestreet`, Jump `jumptrading`, Tower `towerresearchcapital`, HRT `wehrtyou`, DRW `drweng`, Virtu `virtu`, Point72 `point72`, QRT `quberesearchandtechnologies`, WorldQuant `worldquant`), Optiver 官方列表 API 與職缺頁, Millennium Eightfold API (`mlp.eightfold.ai`), Citadel / Citadel Securities 官方 careers 詳情頁 (curl 被 403, 以 WebFetch 讀取).

`各家新增檔數`: Jane Street `5`, Jump Trading `6` (既有 `7809758` 沿用), Tower Research `6`, Hudson River Trading `5`, DRW `7` (既有封存檔 `7725410` 沿用, 職缺仍在 DRW 看板上), Virtu `2`, Point72 `1` (台灣), QRT `2`, WorldQuant `3`, Optiver `1`, Millennium `8`, Balyasny `1`, Citadel Securities `4`, Citadel `3`, 共 `54` 檔. IMC 與 Flow Traders 官方看板沒有新加坡或台灣職缺 (IMC `143` 筆, Flow Traders `45` 筆, 皆 `0`).

`Balyasny`: 官方 careers 為單頁應用, 沒有可讀的職缺列表或單筆頁; 唯一新加坡工程職缺 (Macro Software Engineer) 以 Kadoa Quant Jobs 聚合頁為文字來源, 申請入口為官方網站, 投遞前需確認仍開.

`Citadel / Citadel Securities`: 部分職缺為長期人才庫型 (Opportunities may be available from time to time) 或位置標頭與內文不一致 (Trading Platform 標頭含新加坡, 內文寫香港或悉尼; Cloud Platform 標頭含新加坡, 內文團隊在邁阿密或紐約), 已在各檔註明. Reg Reporting 與 Trading Platform 兩個職缺在 Citadel 與 Citadel Securities 兩個官網各有一份相同文案, 分別建檔, 投遞時擇一.

`不納入`: 量化研究員 / 交易員職缺; 實習與新鮮人 (Jane Street 軟體工程與網路實習); 實體機房與網路工程 (Jane Street Data Centre Engineer, Network Engineer, Senior Network Engineer; Optiver Data Center Engineer; Tower Data Center Engineer, Network Engineer; HRT Deployment Engineer, HPC Network Engineer, Senior Network Engineer - Low Latency Trading; QRT Senior Network Engineer; Millennium Network Engineer, Network Security, Vulnerability Management, End User Support); 非工程營運與法規 (Optiver Technology Operations Engineer - Taipei 為交易所與法規申報營運; DRW Infrastructure Engineer 為桌面 IT 支援, DRW Market Technology Specialist 為交易所對口專家).

`評分`: 依 job-analyze 與 2026-12-06 起的語言規則: 履歷已列語言 (Go, Java) 完整給分; 通用 Python 要求算命中, 高效能 Python 給 `60%`; 具名函式庫與框架是缺口; 履歷未列的語言 (C++ 等) 只要不是明示年資門檻或低延遲等領域綁定, 給 `80%`; 明示 `4+ / 5+ / 7+` 年 C++ 或低延遲 / FPGA / kdb+ / FIX 屬硬缺口. Kubernetes 與 Terraform 只算部署使用. Point72 台灣職缺不因地點折分, 搬遷與再任前提寫入敘事.

## 2026-12-07 指定 19 家公司 新加坡 / 台灣 工程職缺掃描 (Shuk t76u, t77u)

`範圍`: Agoda, Binance, Amazon Web Services, ByteDance, Mastercard, Visa, PayPal, Microsoft, Apple, Snowflake, DBS Bank, OpenAI, Anthropic, OKX, Dell, Databricks, Tencent, TikTok, TSMC. 只收軟體或基礎設施工程, 約 Senior / Staff / Lead / EM 以上, 加上明顯強對位的中階職缺; 排除實習, 應屆, 業務, 解決方案 / 售前 / FDE 類, 硬體, 純 ML 研究. 依 t77u 指示, 保留的職缺不論分數都建檔, `65` 分以下附缺口分析.

`另行排除的類別` (仍屬工程但不在主線, 只計數不建檔): 純前端與行動端 (iOS / Android / Flutter), 資安專職 (應用安全, 雲安全, 威脅偵測), 演算法 / ML 模型 / 資料科學, 分析型資料工程, 技術支援 (TechOps).

`來源與結果`:

| 公司 | 來源 | 新加坡 / 台灣 工程職缺 | 新建 |
| --- | --- | --- | --- |
| OKX | Greenhouse board API (`okx`) | 新加坡 (多數同掛香港) 約 90 筆工程相關, 保留 40 筆 (含庫內 7 筆既有) | `33` |
| TikTok | lifeattiktok.com 公開職缺 API, 新加坡 R&D | 180 筆 R&D, 保留 28 筆 (含 2 筆既有) | `26` |
| ByteDance | joinbytedance.com API 對本機回 Akamai Access Denied, 改用 MyCareersFuture | MCF 87 筆, 工程約 60 筆 (多為同名雙薪帶), 保留 10 筆 (含 2 筆既有) | `8` |
| Apple | jobs.apple.com 職缺 API | 新加坡 132 筆, 軟體工程約 40 筆, 保留 17 筆 (含 2 筆既有, 1 筆封存); 台灣 21 筆全為硬體 / 供應鏈 | `14` |
| Binance | Greenhouse EU board API (`binance`) | 含新加坡 / 台灣地點約 34 筆工程, 保留 8 筆 (含 1 筆既有) | `7` |
| DBS Bank | MyCareersFuture (官方站未能直取) | MCF 可見工程約 10 筆, 保留 3 筆 (另 1 筆既有) | `3` |
| Visa | MyCareersFuture (官方 Workday 回 Cloudflare 429) | 3 筆工程 (含 1 筆既有) | `2` |
| Amazon / AWS | amazon.jobs search API | 新加坡工程多為解決方案 / ProServe / 資料中心設施, FDE 2 筆 (1 筆既有, 1 筆同文); 台灣有 Ring 的 SDM | `1` |
| Agoda | Greenhouse (`agoda`) | 新加坡 2 筆工程: Staff GenAI (既有), 另一筆是 Bangkok / Singapore / Gurugram 的人才池貼文, 無具體職缺內容, 不建檔 | `0` |
| Databricks | Greenhouse (`databricks`) | 新加坡只有 Field Engineering 與解決方案類 (排除); 既有 Sr. Staff FDE 仍在列 | `0` |
| Snowflake | Ashby (`snowflake`) | 新加坡只有 Technical Architect (服務交付) 與售前; 既有 Senior AI/ML Architect 不在列 | `0` |
| OpenAI | Ashby (`openai`) | 新加坡為 Applied AI (客戶面向), 支援與製造硬體職缺, 無核心工程 | `0` |
| Anthropic | Greenhouse (`anthropic`) | 新加坡 / 台灣 10 筆全為業務, 財務, 招募 | `0` |
| Microsoft | Eightfold API `apply.careers.microsoft.com/api/pcsx/search` | 第一頁可讀, 之後持續 429 (約 20 分鐘), 未完成; MCF 上新加坡只有銷售, 設施與支援. 2026-12-11 改用瀏覽器補齊, 見上方 Microsoft 一節 | `0` |
| Mastercard, PayPal, Dell, Tencent | Workday CXS API | 當日四家都回 Cloudflare 驗證 429; MCF 上 PayPal 只有業務, Dell 只有產品管理, Mastercard 與 Tencent 無結果 | `0` |
| TSMC | careers.tsmc.com | 整站 403 (Cloudflare), 需瀏覽器 | `0` |

`去重與既有檔`: OKX Core Infrastructure (`71`), Principal AI Engineer (`54`), Principal Agent Infrastructure (`46`, APAC 版 7671576003 視為同職缺), 以及封存區的 Application Architect (`82`, closed), Infrastructure Stability Architect (`80`, closed), AI Application Architect (`79`), Staff Kubernetes (`68`) 仍在 Greenhouse 列出, 檔案與狀態未改. Apple 的封存檔 Senior Site Reliability Engineer (200675997, `87`, closed) 也再次在列, 未改. TikTok Software Architect Open Platform (`74`) 與 Senior LBS (`70`), ByteDance Senior AML Engine (`74`) 與 NoSQL Graph (`66`), Apple Senior Backend G&A (`66`), Agoda Staff GenAI (`77`), Binance Developer Experience (`70`), Visa Staff SWE (`73`), DBS Senior Associate Backend (`74`), AWS Sr FDE (`63`) 沿用. 雙胞胎與同文職缺 (TikTok Money Platform 兩筆, Governance Platform IC 與 Tech Lead, Binance KYC 與 KYB, Apple Senior Java Backend 與 Full Stack Java, DBS AVP 與 VP Cloud Engineer) 分開建檔但在檔內註記只投一檔.

`前雇主`: ByteDance 與 TikTok 的檔案都在 `風險與紅旗` 加了回聘註記. 庫內既有 ByteDance 檔寫的是`投遞必問`與`必須先過回聘`, 庫內與記憶沒有明文冷卻期規定.

`台灣`: 只有 Amazon 台北 Software Development Manager (`70`) 一筆在範圍內, 地點寫台灣並註記搬遷. Apple 台灣全為硬體, TSMC 被擋.

`檔數`: 新建 `94` 檔.

## 2026-12-08 量化公司重爬 (新加坡 / 台灣, 不含 Squarepoint Capital)

`範圍`: 自營交易 Jane Street, Citadel Securities, Optiver, IMC, Jump Trading, Tower Research, HRT, DRW, Flow Traders, Virtu; 避險基金 Citadel, Millennium, Point72 / Cubist, Balyasny, QRT, WorldQuant; 本地 Grasshopper; 加密貨幣 Wintermute, GSR, Presto Labs, Amber Group; 另擴大到 Two Sigma, SIG, XTX Markets, Akuna, Graviton, Headlands, Marshall Wace, Man Group, D. E. Shaw, Schonfeld, Auros, Flowdesk, QCP, Keyrock, B2C2, AlphaGrep, Vatic, Eclipse, Jump Crypto, Selini, ExodusPoint, Kronos, Kaiyuan, Maven. 依 Shuk 指示 Squarepoint Capital 不重爬. 本輪規則: 新加坡 / 台灣的工程職缺 (含網路, 機房, 基礎設施, 資安, 交易支援工程) 不論分數一律建檔; 量化研究 / 交易員, 實習, 非工程營運與業務不建檔. 上一輪以 `實體機房與網路工程` 或 `非工程營運` 排除的職缺, 本輪依新規則補建.

`來源`: Greenhouse board API (`janestreet`, `jumptrading`, `towerresearchcapital`, `wehrtyou`, `drweng`, `virtu`, `quberesearchandtechnologies`, `worldquant`, `optiverus`, `xtxmarketstechnologies`, `aurosglobal`, `akunacapital`, `gravitonresearchcapital`, `flowdesk`, `schonfeld`, `headlandstechnologiesllc` 等), Millennium Eightfold API, Citadel / Citadel Securities 官方詳情頁 (curl 被 Cloudflare 403, 以 WebFetch 讀取, sitemap 核對), D. E. Shaw 官方職缺頁, MyCareersFuture API (DRW, Balyasny, QCP).

`新建 47 檔`: Jane Street `5`, Jump `1`, Tower `3`, HRT `5`, DRW `2` (含 MCF 限定 Software Engineer), Virtu `1`, QRT `3`, Optiver `2`, Millennium `4`, Citadel `3`, Citadel Securities `4`, Balyasny `1` (MCF), XTX Markets `2`, Auros `1`, Akuna `1`, Graviton `1`, Flowdesk `2`, Schonfeld `1`, QCP `1` (MCF), D. E. Shaw `1`, Headlands `3`. 新公司資料夾: `xtx_markets`, `auros`, `akuna_capital`, `graviton`, `flowdesk`, `schonfeld`, `qcp_capital`, `de_shaw`, `headlands`.

`既有檔核對`: 庫內量化公司既有檔 (含封存的 DRW `7725410` 與 Tower `7995006`) 2026-12-08 全部仍在各自看板 / sitemap 上, 沒有下架, 狀態未改. Balyasny Macro Software Engineer 另在 MCF 上架 (`MCF-2026-2109280`), 可作為官方管道, 檔案未改.

`地點不一致與雙實體`: HRT HPC Network Engineer 標頭含新加坡但 offices 只列紐約; QRT Linux Production Engineer 標頭香港, offices 香港與新加坡; QRT Quantitative Developer - C++ 標頭香港, offices 只列新加坡; Headlands 三檔標頭與內文只列歐美, offices 另列新加坡與 Remote - APAC; Citadel Securities Quantitative Developer/Research Engineer 標頭含 Zurich, 內文含 Chicago. Citadel 與 Citadel Securities 各有一份 SRE (內文不同), 分別建檔. Balyasny MCF 職缺的公司介紹模板未列新加坡, 但刊登實體為 BAM (Singapore) Pte. Ltd.

`長期在架`: HRT Senior Network Engineer - Low Latency Trading (2019-11), Virtu Electronic Trading Support Specialist (2020-10), Jane Street Data Centre Engineer (2023-04), Senior Network Engineer (2024-03), Cybersecurity Engineer - Detection and Response (2024-09), HRT HPC Network Engineer (2025-09).

`不建檔`: Jane Street Software Engineer 與 Network Engineer (皆為 Summer Internship), Data Centre Facilities Engineer (Real Estate Engineering, 設施工程非 IT); HRT Software Engineer - Low Level (C++) `6345536` (內文寫香港辦公室, offices 雖含新加坡), Algo Developer (量化研究), Technical Project Manager `6705240` (專案管理); Tower Senior Project Manager `8288356` (專案管理); WorldQuant Data Scientist 台北 `4069485006` (Research 部門, 機器學習建模, 2023 發佈) 與 Technology Talent Network (人才池); Point72 / Cubist Data Scientist (研究); Jump Campus Systems Engineer (實習); Amber Group 新加坡 Quant Intern; GSR 新加坡只有交易與營運; Dymon Asia Application Support Lead (非量化公司, 不在範圍).

`沒有新加坡 / 台灣工程職缺`: IMC (MCF 只有 PA 與司機), Flow Traders, Grasshopper (官網 technology 頁無職缺), GSR, Presto Labs (Lever 2 筆皆非新加坡), Amber Group, Point72 (無新增), Wintermute (只有既有 Infrastructure Engineer), Two Sigma, SIG (APAC 只有雪梨與香港), Man Group, Marshall Wace (Greenhouse 只有應屆 / 實習 board, 主站逾時), Eclipse, Keyrock, B2C2, AlphaGrep (印度 / 上海), Vatic, Jump Crypto, Selini (只有研究員), ExodusPoint (只有通用投資頁).

`無法讀取`: Kronos Research (Greenhouse board 與官網 careers 皆 404), Kaiyuan (官網連不上), Maven Securities (職缺頁有機器人驗證), Marshall Wace 主站 (逾時).

`評分`: 沿用 job-analyze 與 jd README `語言評分`: 履歷語言與通用 Python 滿分; 其他非硬性語言給 `80%`; 量化公司偏好 C++ / Rust 與高效能 Python 給 `60%`; 明示年資門檻與領域綁定 (低延遲 C++, kdb+/q, FIX, pandas / NumPy) 為缺口. Kubernetes 與 Terraform 只算部署使用.

## 2026-12-08 補建手寫 Google 頁上未建檔的 6 個職缺 (Shuk pt84u)

`來源`: 原本手寫的 Google 與 Airwallex 公司頁 (commit `88c950b` 之前). 手寫 Google 頁列出 22 個職缺, 其中 6 個沒有 JD 檔, 先前在本檔記為 `未建檔 (低於 50)`; 依指示補建. 手寫 Airwallex 頁 53 列全部已有 JD 檔 (含封存), 不需補建.

`官方頁狀態 (2026-12-08)`: Staff Partner FDE GenAI (`124326910145503942`), AI Outcome Customer Engineer (`127719054109483718`), Data and Analytics Lead (`101445527979074246`), AI Customer Engineer (`90361634727305926`), Staff SWE BMC Software (`75103981377856198`) 官方頁仍開 (有 Apply 按鈕). Staff Information Security Engineer, Product Security (`95378910295794374`) 官方頁顯示 `Job not found. This job may have been taken down.`, 全文取自 2026-12-06 與 2026-12-07 的官方頁快取, 標 `closed` 並直接放入 `archived/google/`.

`重評 (手寫頁參考分數 -> 本次)`: Staff Partner FDE GenAI `46` -> `46`; AI Outcome Customer Engineer `46` -> `44`; Data and Analytics Lead `40` -> `40`; Staff Information Security Engineer `34` -> `32`; AI Customer Engineer `32` -> `32`; Staff SWE BMC Software `18` -> `18`. 6 檔都附缺口分析.

`Google 公司頁`: 由 `27` 列增為 `33` 列 (含封存 `10` 列).

`檔數`: 含封存共 `570` 檔.

## 2026-12-09 Google Careers 新加坡 / 台灣工程職缺全量掃描 (Shuk pt86u)

`選取方式`: 使用者要求把 Google Careers 上新加坡與台灣的工程職缺全部收錄, 不論分數都建檔 (一般門檻 `65` 不適用). 工程定義為技術職: 軟體, SRE, TPM, 硬體 / 晶片 / 製造, 資料中心, 網路, 資安, ML / 研究, 客戶 / 解決方案工程師, 工程經理與技術主管. 排除純銷售, 行銷, 財務, 法務, HR, 招募, 非技術營運與實習.

`來源與方法`: 官方 Google Careers 搜尋結果頁 `?location=Singapore&page=N` (`141` 筆, 8 頁) 與 `?location=Taiwan&page=N` (`56` 筆, 3 頁), 每頁 20 筆; 頁面內嵌的 `ds:1` 資料含完整職責與任職要求, 不需另抓詳情頁. 另以 `Taipei` (`41`), `New Taipei` (`20`), `Hsinchu` (`53`), `Changhua` (`1`), `Taichung` / `Kaohsiung` / `Tainan` (各 `3`) 交叉核對, 沒有 `Taiwan` 結果以外的新編號. 全程 `200`, 沒有限流. 原始頁存在 box 的 `/workspace/google-sweep-raw/`.

`結果`: 去重後 `195` 個職缺編號 (新加坡 `139`, 台灣 `54`, 兩地皆列 `2`); 工程職缺 `105` 個 (新加坡 `68`, 台灣 `35`, 兩地 `2`). 庫內已有 `21` 個 (含 Full Stack 重新上架合併), 新建 `84` 檔 (新加坡 `54`, 台灣 `29`, 兩地 `1`). 依職系: 客戶 / 解決方案工程 `25`, 軟體工程 / 工程管理 `18`, 硬體 / 晶片 / 製造 `15`, TPM `10`, 研究 / ML 研究工程 `6`, 資料中心維運 `5`, 資安 `5`.

`新檔分數分布`: `65` 以上 `5` 檔 (Business Mobile App Payments `68`, Senior TPM AI Outcome Engineering `66`, SWE III Android Velocity AI Agents `66`, Strategic Cloud Engineer Data Analytics 6 年版 `66`, Android App Security `65`); `50-64` 的拉伸型 `16` 檔; 其餘為職系不符 (硬體, 研究, 語言條件, 資料中心現場) 的門檻參照. 每檔都內嵌缺口分析.

`合併`: Software Engineer III, Full Stack (卡片代碼化) 原編號 `97266496882778822` 已 Job not found, 同一職缺以 `113520634184508102` 重新上架 (內容逐字相同), 就地更新原檔編號與連結, `created`, `status`, 分數不變, 未另建檔.

`重新上架`: Software Engineering Manager, Cloud and Third-Party Platform Security 以新編號 `121094482593489606` 重新上架; 舊檔 (`97570282872414918`) 已封存且封存檔不得回到主表, 因此另建 `software_engineering_manager.cloud_and_third_party_platform_security_repost.md`, 沿用 `62` 分.

`庫內現役但已下架`: Technical Solutions Engineer, Cloud Billing (`133385136027640518`) 官方頁顯示 Job not found, 搜尋結果也沒有; 依指示只回報, 未改狀態.

`邊界判斷 (未收為工程職缺)`: Program Manager, Data Center Equipment Delivery (供應鏈 / 營建 PM), Manager, AI and Infrastructure Strategic Initiatives (業務開發), Data Transformation Lead (廣告量測顧問), AI Value Creation Senior Principal (價值銷售), Director, Singapore/Malaysia Core (銷售), GSOC Supervisor (實體保全), Open Career Opportunities, Wing (無 JD 內容), 以及 7 個 2027 實習.

`評分`: 沿用 job-analyze 與 jd README `語言評分`; Kubernetes 與 Terraform 只到部署; Python 只算腳本; 不宣稱 X509, 低延遲 C++, DB 引擎內部, 量化, 卡組織 / 發卡, 清算, 帳本設計. 中文流利視為推論 (台灣出身, 全程台灣受教育); 日語, 韓語, 泰語, 印尼語為硬性缺口. 台灣職缺不因地點折抵, 搬遷寫在檔內.

`封存掃描`: `archive_stale.py --dry-run` 列出 12 檔可封存 (Jump Senior SWE Core Development 與 11 個 TSMC); 使用者先前尚未決定, 本次未執行.

`檔數`: 含封存共 `654` 檔.

## 2026-12-09 NVIDIA 新加坡 / 台灣工程職缺全量掃描 (Shuk pt96u)

`選取方式`: 使用者要求解析 NVIDIA 在新加坡與台灣的職缺, 工程職缺全部建檔, 不論分數. 工程定義為技術職: 軟體 / 韌體 / 系統軟體, SRE 與測試, 雲端與基礎設施, 解決方案架構, 硬體 / ASIC / VLSI / 驗證 / 封裝 / 製造工程, 資料中心, 網路, TPM 與工程經理, AI 研究與開發者關係. 排除實習 (含台灣 RDSS 替代役實習, 共 `41`), 純銷售 (Senior Account Manager 2), HR (2), 財務稽核 (Internal Auditor), 供應鏈 / 採購 (Substrates Commodity Manager), 營運規劃 (Regional Planner, Fulfillment and Logistics PM), 不動產 / 辦公室設計 (Director Real Estate Development, Workplace Designer) 與技術培訓內容職 (Senior Technical Trainer and Content Developer), 共 `11`.

`來源與方法`: NVIDIA 官方 Workday 職缺站 `nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite` 的公開 CXS JSON 端點: `POST /wday/cxs/nvidia/NVIDIAExternalCareerSite/jobs` 以 `locationHierarchy1` (Singapore `2fcb99c455831013ea52df1adb7432a8`, Taiwan `2fcb99c455831013ea52ed162d4932c0`) 與 `locations` (新加坡 3 處, 台灣 Hsinchu / Taipei / Remote) 兩種篩選互相交叉核對, 兩者皆回 `158` 筆, 每頁 20 筆; 再以 `GET /wday/cxs/nvidia/NVIDIAExternalCareerSite/job/<externalPath>` 逐筆取全文. 列表端點約每 5 頁會回 `429`, 退避 5-25 秒後重試即可; 詳情端點以 `curl` 逐筆連續取會偶發逾時, 需間隔 0.5 秒以上. 原始 JSON 存在 box 的 `/workspace/nvidia-sweep-raw/` (`list_*.json`, `jobs/`, `parsed.json`).

`結果`: 職缺編號去重後 `158` 個 (新加坡 `24`, 台灣 `134`; 含 2 地點以上的職缺, 皆為台北 + 新竹或新加坡現場 + 遠端); 納入工程職缺 `106` 個 (新加坡 `20`, 台灣 `86`), 全部新建檔, 庫內與 `archived/` 原本沒有任何 NVIDIA 檔案. 依職系: 硬體 / 晶片 / 製造 `56`, 韌體 / 系統軟體 `14`, 軟體 / SRE / 測試 / 網路 `9`, TPM / 專案管理 `9`, 解決方案架構與交付 `9`, 研究 `5`, 開發者關係 `4`.

`分數分布`: `60-69` 1 檔 (Senior SRE Infrastructure `62`), `50-59` 2 檔 (Pre Production Engineer `58`, Senior Test Development Engineer, Data Center System Software `52`), `40-49` 3 檔, `30-39` 8 檔, 其餘 `92` 檔低於 `30`, 以硬體, 晶片, 製造職系 (最低資格是硬體年資) 與研究職 (PhD 與論文) 為主. 每檔都內嵌缺口分析.

`重複的 JD`: 兩份 `AI Research Scientist` (`JR2015372`, `JR2017533`) 與兩份 `Production Application Engineer, Enterprise` (`JR2027808`, `JR2027884`) 內文逐字相同, 只有職缺編號不同, 依規則各自建檔並分數相同, 投遞時擇一即可. 同名但內文不同的 (兩份 `Product Development Engineer`, 兩份 `Senior Mask Layout Design Engineer`, 多份 `Senior Mixed Signal Design Engineer`) 各自獨立建檔, 以職缺編號區分.

`邊界判斷`: Developer Relations Manager 4 檔與 Solutions Architect 類 (客戶面向) 視為技術職收錄; Senior Technical Customer Program Manager, Product Program Manager, NPI TPM 屬 TPM 職系收錄.

`評分`: 沿用 job-analyze 與 jd README `語言評分`; Kubernetes 與 Terraform 只到部署; Python 只算腳本與簡單測試; 不宣稱 CUDA / GPU 程式設計, ASIC / 硬體, 低延遲 C++, DB 引擎內部, 量化等經驗; 明示年資門檻的 C++ (`3+ years C++`) 與具名框架 (PyTorch, HuggingFace) 算缺口. 台灣職缺不因地點折抵, 搬遷寫在檔內.

`posted`: 取 Workday 的 `startDate`; 官方列表只顯示 `Posted 30+ Days Ago` 等相對時間.

`檔數`: 含封存共 `760` 檔.

## 2026-12-10 澳洲工程職缺掃描 (Shuk pt113u, 延續 pt112u 跨國公司與 job-sources)

`選取方式`: 使用者要求 job-sources 掃描看到的澳洲工程職缺全部建檔, 不論分數 (只過濾非工程與客戶面向銷售 / 售前 / 支援 / 實習 / 畢業生職系). 本批的 `地點` 一律寫實際城市 (Sydney / Melbourne / Canberra 等, Australia); 簽證擔保只在原文有寫時才記, 其餘一律列入 `投遞前必問`.

`來源與方法`: 官方 API 或官方職缺頁, 全文取回後建檔, 不憑記憶補內容. Greenhouse 與 Ashby 公開 JSON (Stripe, Block, Databricks, Elastic, MongoDB, Ripple, Snowflake, Airwallex, Airtasker, Immutable, Mitti, OpenAI, Anthropic, Zip, Binance); Amazon `amazon.jobs` 搜尋 JSON (`normalized_country_code=AUS`); Google Careers `ds:1` 內嵌資料; TikTok `api.lifeattiktok.com` 公開職缺 API (澳洲全為 Sydney); Oracle HCM `recruitingCEJobRequisitions` (JPMorganChase, Westpac, Oracle); Macquarie 官方職缺站 HTML; Canva SmartRecruiters; Tyro Teamtailor; REA Group 官方頁; Xero 官方職缺; Built In `country=AUS` 搜尋 (只收強匹配的 7 檔, 見下).

`結果`: 新建 `224` 檔 (澳洲), 庫內共 `984` 檔. 依公司: Macquarie `61`, Westpac `34`, Amazon `24`, Xero `16`, TikTok `15`, Airwallex `10`, Google `10`, Binance `7` (只收原文含 Australia 的多地點職缺), OpenAI `4`, Canva `4`, Commonwealth Bank `4`, Zip `3`, Snowflake `3`, Oracle `3`, REA Group `3`, Stripe `2`, Block `2`, Databricks `2`, Elastic `2`, Ripple `2`, Anthropic `2`, Immutable `2`, Tyro `2`, MongoDB `1`, Mitti (SafetyCulture) `1`, Airtasker `1`, JPMorganChase `1`, Megaport `1`, Bright Data `1`, EatClub `1`. 全部 `status: not_applied`.

`分數分布`: `80 以上` 10 檔, `65-79` 28 檔, `50-64` 54 檔, `50 以下` 132 檔 (多為資安, 前端, 經理 / 總監, 低程式碼 / 企業套裝, 客戶面向或 AI / 資料軌道). `65` 以上共 `38` 檔, 內嵌缺口分析者為 `65` 以下 `186` 檔.

`分數怎麼來`: 規則式評分 (證據與缺口 regex 加權, 與履歷 Resume.md 對照) 起算; 所有 `60` 分以上的職缺, 以及 Macquarie 全部後端 / SRE / 平台職缺與 Westpac, Xero, Stripe, Zip, Airwallex, TikTok, Block, JPMorganChase, Built In 入選職缺, 都再由人工讀原文覆核後以人工分數為準 (檔內 `其他條件` 註明). 不宣稱的經驗 (GCP, 直屬主管, RAG, 卡片發行, 清算, 帳本設計, 核心銀行, Temporal / DBOS, 前端 / TypeScript 生產) 一律列為缺口; Python 只算腳本與簡單測試; Kubernetes 與 Terraform 只算部署.

`跳過`: (1) 庫內已有同網址或同職缺編號者不重建; (2) Macquarie 發佈日 `2026-06-10` 之前的 5 檔 (Principal Engineer 2025-06, Staff Engineer 2025-11, Lead Engineer 2025-10, Senior Engineer / Tech Lead Cloud and Analytics 2026-03, Engineer 2026-03) 視為過期不收; (3) Built In 其餘約 `183` 張工程卡片 (多為前端, 資料科學, 國防或政府公民限定, 非 Senior 以上, 或與官方來源重複) 未建檔, 只收 CommBank 4 檔 Staff (含 Payments Technology), EatClub Backend (Payments), Megaport Senior Backend, Bright Data Backend Go 共 7 檔; (4) 客戶面向售前 / 解決方案架構 / 支援 / 技術服務, 實習與畢業生職系, 以及硬體 / 土木 / 電機職缺不建檔.

`未涵蓋的來源`: CBA 官方 Workday, ANZ, NAB, Linktree, LinkedIn 無法以公開 API 取回全文 (被擋或需登入), 只能經 Built In 看到少數 CBA 職缺; IBM Application Developer 詳情頁取回為空, 未建檔. 後續掃描要補這幾個來源.

`封存`: 本批全部為取回當下仍開放的職缺, 沒有需要封存的新檔 (`archive_stale.py --dry-run` 列出的 12 檔舊檔與本批無關, 使用者先前尚未決定, 本次未執行).

`posted`: TikTok 官方 API 不提供發佈日, 欄位為 `null`; Built In 的 `N Days Ago` 以 2026-12-10 回推.

`澳洲工作權`: 使用者是新加坡 PR, 沒有澳洲工作權; 本批每檔都在 `投遞前必問` 寫明簽證擔保意願與時程, 原文有寫明簽證或公民限定者另列於紅旗 (Amazon / Google 部分職缺要求澳洲公民或政府安全許可, Westpac Senior Engineer - Mainframe and AI 要求澳洲 PR 或完整工作權, 這 13 檔分數上限 `30`).

`地點篩選`: index 的國家篩選新增 `澳洲 / 美國 / 日本` (`build_jd_index.py` 的 `country_of`, 優先序 新加坡 > 台灣 > 澳洲 > 日本 > 美國); 多地點職缺依優先序歸類, 因此 Binance 7 檔 (地點同時列新加坡) 歸 `新加坡`.

`檔數`: 含封存共 `984` 檔.

## 2026-12-10 單檔新增: Google Software Engineering Manager, Cloud AI/ML Infrastructure (台北)

`來源`: LinkedIn `https://www.linkedin.com/jobs/view/4499350044/` 與官方 Google Careers `131418415741969094` (location=Taiwan), 兩處職責與任職要求一致, 原文全文建檔於 `google/software_engineering_manager.cloud_aiml_infrastructure.md`. 與同團隊 IC 職 `senior_software_engineer.cloud_aiml_infrastructure.md` (`58`) 為姊妹職缺.

`評分`: `62`. 最低要求 `8` 年開發與 `3` 年技術領導達標; `2` 年 people management or team leadership 只達 team leadership 側 (帶 3-6 人, 從沒做過績效考核), 職責要定期做績效與發展談話; Preferred 的 LLM / ML 基礎設施與 GPU / TPU 弱 (只有 TSMC 手寫 GPU inference 排程); 沒有 GCP. `role_type: manager`, index 的路線為 `manager` (People Manager), 地點 `台灣`.

`檔數`: 含封存共 `985` 檔.
