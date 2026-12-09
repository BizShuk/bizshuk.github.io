# 來源網站的實測方法 (Site Reference)

來源清單: [job.site](job.site). 最後實測: 2026-12-04 (box 環境, 無瀏覽器, 無登入). 實測結果會變, 失敗時以 `curl -I` 重測並更新本表.

`狀態`: `API` = 有公開 JSON, `SSR` = 伺服器渲染 HTML 可解析, `瀏覽器` = 前端渲染或擋非瀏覽器請求, 需桌面操作, `登入` = 需要使用者帳號.

| 網站 | 狀態 | 方法 | 備註 |
| --- | --- | --- | --- |
| `mycareersfuture.gov.sg` | `API` (腳本 `mcf`) | `POST https://api.mycareersfuture.gov.sg/v2/search?limit=100&page=0`, body `{"search":"<詞>","sortBy":["new_posting_date"]}`; 全文 `GET /v2/jobs/<uuid>` | 全詞比對 (AND), 多跑幾個詞; 結果含 `postedCompany` (發佈者) 與 `hiringCompany` (真雇主, 仲介代貼時有值); 詳情含 `minimumYearsExperience`, `expiryDate`; 薪資多半有 |
| `www.linkedin.com` | `API` (腳本 `linkedin`) | 搜尋 `GET https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords=<詞>&location=Singapore&f_TPR=r1209600&sortBy=DD&start=<0,25,..>`; 全文 `GET https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/<id>` | 訪客端點, 不需登入; 偶發 `429`, 需間隔 1.5 秒以上並退避; 搜尋結果只有卡片, 要讀全文須另取; 與 `job-analyze/references/access.md` 寫的`LinkedIn 不可用` 不同, 該表指的是登入後的頁面 |
| `builtin.com` | `SSR` (腳本 `builtin`) | `GET https://builtin.com/jobs?search=<詞>&country=SGP`, 解析頁內 JSON-LD `ItemList` (職稱, 連結, 摘要); 全文 `GET https://builtin.com/job/<slug>/<id>` | 列表沒有公司與發佈日, 詳情頁才有 (`Posted N Months Ago`); 有 4 個月前的舊貼, 讀全文時查日期; 庫內已有 `source: builtin` 慣例 |
| `remotive.com` | `API` (腳本 `remotive`) | `GET https://remotive.com/api/remote-jobs?category=software-dev&search=<詞>` | 全是遠端, 看 `candidate_required_location`, 只收 Worldwide / APAC / Singapore; 新加坡 PR 在地職缺為主時產出少 |
| `sg.jobstreet.com` | `瀏覽器` | 非瀏覽器請求回 `403` | 先前 (2026-11-24) 經桌面操作可開搜尋頁; 走 job-analyze 的第 2 層, 腳本不處理 |
| `sg.indeed.com` | `瀏覽器` | 首頁回 `403`, `/rss` 回 `404` | Cloudflare 擋; 走桌面操作, 腳本不處理 |
| `www.flexjobs.com` | `瀏覽器` + `登入` | `curl` 連線被重設 (HTTP/2 `INTERNAL_ERROR`); 職缺內容需付費帳號 | 不處理 |
| `careervault.io` | `瀏覽器` | 首頁 `200`, 搜尋頁回 Cloudflare `Just a moment` (`403`) | 遠端職缺, 價值低, 不處理 |
| `dynamitejobs.com` | `瀏覽器` | 頁面 `200`, 但職缺清單由前端載入, 靜態 HTML 沒有職缺 | 全遠端; 有搜尋參數 `?text=`, 需瀏覽器 |
| `justremote.co` | `瀏覽器` | 頁面 `200`, 分類頁靜態 HTML 只有一筆, 其餘前端載入 | 全遠端, 多為美國居民限定 |
| `remotejobsfinder.co` | `SSR` 但低價值 | `sitemap_listings_active.xml` 有約 3,900 筆, `3,933` 筆是 USA 遠端, 新加坡 `0` 筆 | 美國居民限定居多, 不納入預設來源 |
| `jobcube.sg` | `瀏覽器` | 頁面 `200`, 職缺為前端渲染; 它是 Jooble 聚合 (`/<Keyword>-jobs-in-Singapore`) | 聚合別站職缺, 與 MCF / LinkedIn 重疊, 不處理 |
| `my.greenhouse.io` | `登入` | `406` / `302` 到登入頁, 是求職者後台不是搜尋站 | 不處理. 要看個別公司職缺走 Greenhouse 板 API (見下) |

## 目標公司職缺站

公司職缺站是預設來源, 與上面的聚合站一起掃, 不是只在使用者點名公司時才用. 來源清單: [company.site](company.site). 每家公司的 ATS, API, slug, 與本輪實測見 [companies.md](companies.md).

常見公開 API (細節與例外以 `companies.md` 為準):

| ATS | 端點 | 本輪實測摘要 |
| --- | --- | --- |
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/<slug>/jobs?content=true` | Adyen, Agoda, Ambiq, Anthropic, Binance, Coupang, Databricks, DRW, GovTech, Jump Trading, Motional, OKX, Squarepoint, StraitsX, Stripe, Thunes, Tower Research, Workato, Zscaler 等 `200` |
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/<slug>` | Airwallex, OpenAI, RevenueCat, Snowflake `200` (部分回應很大). 不要用 `shield` 這塊板 (是別家公司) |
| SmartRecruiters | `https://api.smartrecruiters.com/v1/companies/<X>/postings` | Grab, Wise, Delivery Hero (foodpanda) `200` |
| Workable | `https://apply.workable.com/api/v1/widget/accounts/<slug>` | YouTrip `youtrip`, SHIELD `shield-1` `200` |
| Workday CXS | `POST https://<tenant>.wd<N>.myworkdayjobs.com/wday/cxs/<tenant>/<site>/jobs` | 本輪 Visa, Tencent, DBS, Rakuten, Mastercard, Red Hat, NTT Limited 都 `429`; Visa 先前已驗證可用 |
| Rippling | `https://ats.rippling.com/api/v2/board/<slug>/jobs` | Flo Energy `flo-energy` `200` |
| Recruitee | `https://<host>/api/offers` | OGP `careers.open.gov.sg/api/offers` `200` |
| Amazon Jobs | `https://www.amazon.jobs/en/search.json?loc_query=Singapore&normalized_country_code[]=SGP` | `200`, 本輪新加坡 `hits=121` |

取清單後篩新加坡 / APAC / Worldwide, 其餘步驟與網站來源相同.

## 其他國家的來源目錄

按國家整理的來源目錄 (各國職缺網站, 本土公司, 跨國公司總表, 工作權) 在 [pkg/resume/job-sources/](../../../../pkg/resume/job-sources/README.md). 目前有 [澳洲](../../../../pkg/resume/job-sources/australia.md) 與 [跨國公司總表](../../../../pkg/resume/job-sources/multinationals.md). 新加坡的掃描輸入仍以本目錄的 `job.site` / `company.site` 為準.

## 擴充一個來源

1. 先用 `curl` 確認不被擋 (`200` 且內容有職缺, 不是 Cloudflare 頁).
2. 在 `scripts/discover.py` 新增 `src_<name>(queries, limit, **_)`, 回傳含 `source`, `source_site`, `id`, `title`, `company`, `location`, `posted`, `url`, `agency` 的 dict 清單, 並加進 `SOURCES`.
3. 在 `fetch` 加全文解析, 更新本表.

## Gmail `Work/job` (職缺通知與招募信)

最後實測: 2026-12-04. 這不是 `job.site` 裡的網站, 是網站搜尋的補充來源, 做法見 [SKILL.md](../SKILL.md) 的 `Gmail source`.

| 項目 | 實測 |
| --- | --- |
| 標籤名稱 | `Work/job` (巢狀在 `Work` 底下) |
| label id | `Label_6126934370334071579` (會變, 掃之前先 `list_labels`) |
| 查詢 | `label:"Work/job" newer_than:30d` 與 `label:Work-job newer_than:30d` 皆可用; MCP 也可把 id 放進 `labelIds` |
| 權限 | 只讀. 不寄信, 不改標籤 |
| 信件類型 | LinkedIn Job Alerts, Built In 每日配對, Google Careers 配對, Standard Chartered jobs2web 通知, 招募員來信. 投遞回條與行銷信略過 |
| 連結 | LinkedIn `/comm/jobs/view/<id>` 可改寫成 `/jobs/view/<id>`; Built In 常包在 `awstrack.me` 裡, 先 decode 或用 `discover.py resolve`; 追蹤連結用 `discover.py fetch` 也會先解析最終 URL |

`30 天窗口` 在 2026-12-04 實測約 `91` 封 (估計值可能偏高, 以翻頁到沒有 `nextPageToken` 為止).
