# 目標公司職缺站 (Company Careers Reference)

來源清單: [company.site](company.site). 公司來自 `pkg/resume/jd/` (含 `archived/`). 最後實測: 2026-12-04 (box 環境, 無瀏覽器, 無登入). 實測結果會變, 失敗時以 `curl` 重測並更新本表.

`company.site` 放的是各公司官方職缺入口 (一人為主的職缺列表或職缺站首頁), 一行一個 URL, 排序方式與 [job.site](job.site) 相同. ByteDance 與 TikTok 分列 `joinbytedance.com` 與 `lifeattiktok.com` (`jobs.bytedance.com` / `careers.tiktok.com` 會導向這兩個站). 同一家公司的 ATS API 不重複寫進 `company.site`, 查詢方法寫在本表.

`狀態`: `API` = 有公開 JSON, `SSR` = 伺服器渲染 HTML 可解析, `瀏覽器` = 前端渲染或擋非瀏覽器請求, `登入` = 需要使用者帳號. `本輪` 是 2026-12-04 對官方入口的 `curl` 結果; `429` / `400` / `403` 表示當日被擋, 但 URL 仍是官方入口 (有的先前已在 `_coverage_notes.md` / `job-analyze/references/access.md` 驗證過).

發現新職缺時, 只收 Worldwide / APAC / Singapore 可應徵者, 與 [SKILL.md](../SKILL.md) 地點規則相同. 取到清單後的去重, 初篩, 讀全文, 評分, 建檔, 與網站來源走同一條路.

## 各 ATS 的通用查詢

| ATS | 清單端點 | 備註 |
| --- | --- | --- |
| Greenhouse | `GET https://boards-api.greenhouse.io/v1/boards/<slug>/jobs?content=true` | 公開, 不需金鑰. 詳情也可再 `GET /v1/boards/<slug>/jobs/<id>`. Binance 職缺頁在 `job-boards.eu.greenhouse.io`, API 仍走這個主機 |
| Ashby | `GET https://api.ashbyhq.com/posting-api/job-board/<slug>` | 公開. 回應可能很大 (Airwallex 約 8 MB, OpenAI / Snowflake 也很大) |
| SmartRecruiters | `GET https://api.smartrecruiters.com/v1/companies/<X>/postings` | 可加 `limit`, `offset`, 地點參數. 單筆 `GET /v1/companies/<X>/postings/<id>`. 公司識別不區分大小寫 (`Grab` / `grab` 相同) |
| Workable | `GET https://apply.workable.com/api/v1/widget/accounts/<slug>` | 回 `jobs` 陣列. `/api/v3/accounts/<slug>/jobs` 當日 `404`, 不要用 |
| Workday CXS | `POST https://<tenant>.wd<N>.myworkdayjobs.com/wday/cxs/<tenant>/<site>/jobs`, body `{"appliedFacets":{},"limit":20,"offset":0,"searchText":""}` | 詳情 `GET .../wday/cxs/<tenant>/<site><externalPath>`. 本輪對 Visa, Tencent, DBS, Rakuten, Mastercard, Red Hat, NTT Limited 都回 `429`; Visa 先前已驗證可用, 失敗時隔一段再試, 不要加速硬打 |
| Rippling | `GET https://ats.rippling.com/api/v2/board/<slug>/jobs` | Flo Energy 的 slug 是 `flo-energy`. 另有 `GET https://api.rippling.com/platform/api/ats/v1/board/<slug>/jobs`. 列表頁 HTML 含 `__NEXT_DATA__` |
| Recruitee | `GET https://<host>/api/offers` | OGP 自訂網域: `https://careers.open.gov.sg/api/offers` (本輪 26 筆) |
| Amazon Jobs | `GET https://www.amazon.jobs/en/search.json?loc_query=Singapore&normalized_country_code[]=SGP&offset=0&result_limit=100` | 本輪新加坡 `hits=121` |
| Feishu / 飛書招聘 | 職缺板網頁 | 未找到穩定的匿名 JSON. PayerMax 社招板 `https://payermax.jobs.feishu.cn/958616` 本輪頁面 `200` |
| SuccessFactors | 職缺站 HTML / 搜尋頁 | NUS, SIA, ST Engineering 的職缺站是 SuccessFactors (jobs2web). 沒有與 Greenhouse 同級的公開 JSON, 先打開職缺列表頁 |
| Eightfold / Phenom | 職缺站搜尋頁 | Autodesk (`jobs.autodesk.com`, 後端 Workday), Citi (`jobs.citi.com` / `citi.eightfold.ai`), Microsoft (`apply.careers.microsoft.com`). 搜尋多半前端載入 |
| Oracle Cloud HCM | 職缺搜尋頁 | JPMorganChase: `https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/jobs` |
| iCIMS | 職缺搜尋頁 | Keysight: `https://jobs.keysight.com/external/jobs`, 登入另走 `*.icims.com` |
| Careers@Gov | 職缺站 / Greenhouse API (部分) | 入口 `https://jobs.careers.gov.sg`. GovTech 職缺頁會帶 `greenhouse.io/embed/job_board/js?for=govtech`, 清單可用 Greenhouse `govtech` 板 (本輪 268 筆). MAS 等其他機構職缺是站內 HRP, 不是同一塊 Greenhouse 板 |
| 自建職缺站 | 各站搜尋頁或已知 JSON | Apple, Google, Meta, ByteDance / TikTok, Sea, Shopify, TSMC, Longbridge 等. 有公開 JSON 的寫在下表, 沒有的走頁面或桌面操作 |

`不要用` `https://api.ashbyhq.com/posting-api/job-board/shield`: 本輪該板存在且回 200, 但職缺是航太 / 推進系統 (例如 Propulsion, Avionics), 不是庫內的詐欺情報公司 SHIELD. SHIELD 的官方板是 Workable `shield-1`.

## 公司表

`庫` 欄: `active` 表示 `pkg/resume/jd/<company>/` 現有檔, `archived` 表示只在或也在 `archived/`.

| 公司 | 官方入口 | ATS | 查詢 | 本輪 | 庫 |
| --- | --- | --- | --- | --- | --- |
| Adyen | `https://careers.adyen.com` | Greenhouse `adyen` | `boards-api.greenhouse.io/v1/boards/adyen/jobs` (248 筆) | 入口 `200` | active |
| Agoda | `https://careersatagoda.com` | Greenhouse `agoda` | `boards-api.greenhouse.io/v1/boards/agoda/jobs` | 入口 `200` | active |
| Airwallex | `https://jobs.ashbyhq.com/airwallex` | Ashby `airwallex` | `api.ashbyhq.com/posting-api/job-board/airwallex` (約 8 MB). 行銷站 `careers.airwallex.com` 也通, 清單以 Ashby 為準; 部分職缺只出現在 MyCareersFuture | 入口 `200` | active |
| Amazon | `https://www.amazon.jobs/en` | Amazon Jobs (自建) | `www.amazon.jobs/en/search.json?loc_query=Singapore&normalized_country_code[]=SGP` | 入口與 JSON `200` | active |
| Ambiq | `https://ambiq.com/careers` | Greenhouse `ambiqmicroinc` | `boards-api.greenhouse.io/v1/boards/ambiqmicroinc/jobs` (37 筆). 職缺頁 `job-boards.greenhouse.io/ambiqmicroinc` | 入口 `200` | archived |
| Anthropic | `https://www.anthropic.com/careers` | Greenhouse `anthropic` | `boards-api.greenhouse.io/v1/boards/anthropic/jobs`. 職缺頁 `job-boards.greenhouse.io/anthropic` | 入口 `200` | active |
| Apple | `https://jobs.apple.com` | Apple (自建) | 新加坡搜尋 `https://jobs.apple.com/en-sg/search?location=singapore-SGP`. 詳情頁可抓, 搜尋 API 需授權 (見 access.md) | 入口與新加坡搜尋 `200` | active |
| Autodesk | `https://jobs.autodesk.com/careers` | Eightfold / Phenom, 後端 Workday | 搜尋頁前端載入. `www.autodesk.com/careers` 本輪 `403`, 不要用 | 入口 `200` | active |
| Binance | `https://job-boards.eu.greenhouse.io/binance` | Greenhouse `binance` | `boards-api.greenhouse.io/v1/boards/binance/jobs` (222 筆). `job-boards.greenhouse.io/binance` 同樣 `200` | 入口 `200` | active |
| ByteDance | `https://joinbytedance.com` | 自建 | `jobs.bytedance.com/en/` 會導向這裡. 清單是前端站, 本輪首頁 `200`, 職缺全文需開職缺頁 | 入口 `200` | active |
| Citibank | `https://jobs.citi.com` | Eightfold + Workday | 搜尋也可走 `https://citi.eightfold.ai/careers`. 本輪未另測 Eightfold JSON | 入口 `200` | active |
| Coupang | `https://www.coupang.jobs` | Greenhouse `coupang` | `boards-api.greenhouse.io/v1/boards/coupang/jobs`. 職缺頁在 `www.coupang.jobs` | 入口 `200` | active |
| Databricks | `https://www.databricks.com/company/careers/open-positions` | Greenhouse `databricks` | `boards-api.greenhouse.io/v1/boards/databricks/jobs`. 職缺頁多在 `databricks.com/company/careers/...` | 入口 `200` (標題為前端殼, 用 API) | active |
| DBS Bank | `https://www.dbs.com/careers/default.page` | Workday `dbs` / `DBS_Careers` | CXS `POST https://dbs.wd3.myworkdayjobs.com/wday/cxs/dbs/DBS_Careers/jobs`. 職缺站 `https://dbs.wd3.myworkdayjobs.com/en-US/DBS_Careers` 本輪 `429` | 行銷入口 `200` | active |
| Dell | `https://jobs.dell.com` | Oracle Cloud HCM | 會導向 `enterpriseplatform.dell.com/hcmUI/CandidateExperience/en/sites/careers`. 搜尋頁前端載入 | 入口 `200` | archived |
| DRW | `https://www.drw.com/careers` | Greenhouse `drweng` | `boards-api.greenhouse.io/v1/boards/drweng/jobs` (149 筆). 行銷頁會導向 `/work-at-drw` | 入口 `200` | archived |
| Flo Energy | `https://ats.rippling.com/flo-energy/jobs` | Rippling `flo-energy` | `ats.rippling.com/api/v2/board/flo-energy/jobs` | 入口與 API `200` | active |
| foodpanda | `https://careers.foodpanda.com` | SmartRecruiters `DeliveryHero` | `api.smartrecruiters.com/v1/companies/DeliveryHero/postings` (本輪 `totalFound=788`). 篩品牌 / 地點, 不要把整個 Delivery Hero 集團都收進來. `www.foodpanda.com/careers` 本輪 Cloudflare `403` | 入口 `200` | active |
| Google | `https://www.google.com/about/careers/applications/jobs/results` | Google Careers (自建) | 搜尋與職缺頁可直取 (見 access.md). 可加地點參數縮到新加坡 | 入口 `200` | active |
| GovTech | `https://jobs.careers.gov.sg` | Careers@Gov + Greenhouse `govtech` | `boards-api.greenhouse.io/v1/boards/govtech/jobs` (268 筆). 職缺頁形如 `jobs.careers.gov.sg/jobs/greenhouse/<id>` | 入口與 API `200` | active |
| Grab | `https://www.grab.careers` | SmartRecruiters `Grab` | `api.smartrecruiters.com/v1/companies/Grab/postings` (本輪 `totalFound=431`). 單筆 `/postings/<id>`. 下架職缺 API 仍可能回 200, 要看 `active` / `visibility` | 入口與 API `200` | active |
| JPMorganChase | `https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/jobs` | Oracle Cloud HCM | 搜尋頁前端載入. 行銷站 `https://www.jpmorganchase.com/careers` 也 `200` | 入口 `200` | active |
| Jump Trading | `https://www.jumptrading.com/careers` | Greenhouse `jumptrading` | `boards-api.greenhouse.io/v1/boards/jumptrading/jobs` (83 筆). 職缺頁 `www.jumptrading.com/hr/job?gh_jid=<id>` | 入口 `200` | archived |
| Keysight | `https://jobs.keysight.com/external/jobs` | iCIMS | 搜尋頁 `200`. 申請登入走 `careers-keysight.icims.com` / `globalcareers-keysight.icims.com` | 入口 `200` | active |
| Longbridge | `https://longbridge.com/sg/en/jobs` | 自建 | 本輪 `curl` `403` (CloudFront). 同日用抓取服務打開, 頁面是官方職缺列表 (新加坡 18 筆等). 無公開 JSON | 頁面存在, `curl` 被擋 | active |
| Mastercard | `https://careers.mastercard.com/us/en` | Workday `mastercard` / `CorporateCareers` | CXS `POST https://mastercard.wd1.myworkdayjobs.com/wday/cxs/mastercard/CorporateCareers/jobs`. Workday 站本輪 `429` | 入口 `200` | active |
| Meta | `https://www.metacareers.com` | 自建 | 非瀏覽器請求回 `400` (與 access.md / `_coverage_notes.md` 一致). 人工入口: `https://www.metacareers.com/jobs?offices%5B0%5D=Singapore` 與 `/jobsearch/` | 入口 `400` | active |
| Microsoft | `https://apply.careers.microsoft.com/careers?lc=Singapore` | Eightfold | 舊 `jobs.careers.microsoft.com` 與 `gcsservices` API 已失效. 搜尋頁前端載入 | 入口 `200` | active |
| Monetary Authority of Singapore | `https://www.mas.gov.sg/careers` | Careers@Gov (HRP) | 行銷頁說明各計畫, 職缺投遞走 `https://jobs.careers.gov.sg` (不是 GovTech 那塊 Greenhouse 板) | 入口 `200` | active |
| Motional | `https://motional.com/open-positions` | Greenhouse `motional` | `boards-api.greenhouse.io/v1/boards/motional/jobs` (76 筆) | 入口 `200` | active |
| NTT | `https://nttlimited.wd3.myworkdayjobs.com/en-US/NTT_Careers` | Workday `nttlimited` / `NTT_Careers` | CXS `POST .../wday/cxs/nttlimited/NTT_Careers/jobs`. 庫內聘用主體是 `NTT SINGAPORE PTE. LTD.` (Aperia), 對應 NTT Limited 這塊板, 不是 NTT DATA 的 `careers.nttdata.com` | 入口 `429` | active |
| National University of Singapore | `https://careers.nus.edu.sg` | SuccessFactors | 列表例如 `/NUS/go/View-All-Jobs/546644/`. 無公開 JSON | 入口 `200` | active |
| Open Government Products | `https://careers.open.gov.sg` | Recruitee | `https://careers.open.gov.sg/api/offers` (26 筆) | 入口與 API `200` | active |
| OKX | `https://job-boards.greenhouse.io/okx` | Greenhouse `okx` | `boards-api.greenhouse.io/v1/boards/okx/jobs` | 入口 `200` | active |
| OpenAI | `https://jobs.ashbyhq.com/openai` | Ashby `openai` | `api.ashbyhq.com/posting-api/job-board/openai` (回應很大) | 入口 `200` | archived |
| PayerMax | `https://payermax.jobs.feishu.cn/958616` | 飛書招聘 | 社招板標題 `Join in PayerMax`. 校招另有 `https://payermax.jobs.feishu.cn/campus/`. 沒有 Greenhouse / Ashby / Workable 板 | 入口 `200` | active |
| Rakuten | `https://rakuten.wd1.myworkdayjobs.com/en-US/RakutenAsia` | Workday `rakuten` / `RakutenAsia` | CXS `POST .../wday/cxs/rakuten/RakutenAsia/jobs`. 庫內有一筆未核對是否同一職缺的 Workday `1039727`, 用這塊板掃新職缺即可 | 入口 `429` | active |
| Red Hat | `https://www.redhat.com/en/jobs` | Workday `redhat` / `Jobs` | 職缺站 `https://redhat.wd5.myworkdayjobs.com/Jobs`. CXS `POST .../wday/cxs/redhat/Jobs/jobs`, 本輪 Workday `429` | 行銷入口 `200` | archived |
| RevenueCat | `https://jobs.ashbyhq.com/revenuecat` | Ashby `revenuecat` | `api.ashbyhq.com/posting-api/job-board/revenuecat` (10 筆) | 入口 `200` | active |
| Sea | `https://career.sea.com` | 自建 | 集團入口, 頁面另連 `careers.shopee.sg`, `careers.garena.com`, `careers.monee.com`. 清單是前端站, 無公開 JSON | 入口 `200` | active |
| SHIELD | `https://shield.com/careers` | Workable `shield-1` | `apply.workable.com/api/v1/widget/accounts/shield-1` (16 筆). 職缺板 `https://apply.workable.com/shield-1/`. 不要用 Ashby `shield` (別家公司) | 入口與 API `200` | active |
| Shopify | `https://www.shopify.com/careers/jobs` | 自建 | 職缺列表頁 `200`. 試過 `/careers/documents/jobs.json` 與 `/careers/api/jobs`, 都是 `404` | 入口 `200` | active |
| Singapore Airlines | `https://careers.singaporeair.com/sia` | SuccessFactors | 行銷頁 `https://www.singaporeair.com/en_UK/sg/careers/` 也 `200`. 無公開 JSON | 入口 `200` | active |
| Snowflake | `https://jobs.ashbyhq.com/snowflake` | Ashby `snowflake` | `api.ashbyhq.com/posting-api/job-board/snowflake` (回應很大) | 入口 `200` | active |
| Societe Generale | `https://careers.societegenerale.com/en` | 自建職缺站 | 可搜新加坡職缺. 本輪未找到與 Greenhouse 同級的公開 JSON | 入口 `200` | archived |
| Squarepoint Capital | `https://www.squarepoint-capital.com/open-opportunities` | Greenhouse `squarepointcapital` | `boards-api.greenhouse.io/v1/boards/squarepointcapital/jobs` (88 筆). slug 是 `squarepointcapital`, 不是 `squarepoint` | 入口 `200` (需允許壓縮) | active (2026-12-06 建檔 2 檔; 新加坡技術職缺多為 Software Developer / Specialist 中階職稱) |
| ST Engineering | `https://careers.stengg.com` | SuccessFactors | 頁內有 `career10.successfactors.com` (`company=singaporet`). 行銷頁 `https://www.stengg.com/en/careers/` 也 `200` | 入口 `200` | active |
| Standard Chartered | `https://jobs.standardchartered.com` | 自建 (jobs2web) | 公開職缺站, 本輪 `200`. `www.sc.com/en/global-careers/` 本輪 `403`, 不要用 | 入口 `200` | active |
| StraitsX | `https://job-boards.greenhouse.io/straitsx` | Greenhouse `straitsx` | `boards-api.greenhouse.io/v1/boards/straitsx/jobs` (38 筆) | 入口 `200` | active |
| Stripe | `https://stripe.com/jobs` | Greenhouse `stripe` | `boards-api.greenhouse.io/v1/boards/stripe/jobs`. 頁面會導向 `https://stripe.com/en-sg/careers` | 入口 `200` | active |
| Tencent | `https://tencent.wd1.myworkdayjobs.com/en-US/Tencent_Careers` | Workday `tencent` / `Tencent_Careers` | CXS `POST .../wday/cxs/tencent/Tencent_Careers/jobs`. 本輪 `429` (與 2026-12-04 庫內紀錄相同) | 入口 `429` | active |
| Thoughtworks | `https://www.thoughtworks.com/en-sg/careers/jobs` | 自建 | 新加坡職缺搜尋頁 `200`. 本輪未測公開 JSON | 入口 `200` | archived |
| Thunes | `https://www.thunes.com/jobs` | Greenhouse `thunes` | `boards-api.greenhouse.io/v1/boards/thunes/jobs` (37 筆). `/jobs` 本輪回 `202` 中間頁 (再導向職缺板); 文化頁 `https://www.thunes.com/life-at-thunes/` 是 `200`. 用 API, 不要只看 `/jobs` 的 HTTP 碼 | API `200`, 入口 `202` | active |
| TikTok | `https://lifeattiktok.com` | 自建 (與 ByteDance 同源) | `careers.tiktok.com` 會導向這裡. 清單是前端站 | 入口 `200` | active |
| Tower Research Capital | `https://www.tower-research.com/open-positions` | Greenhouse `towerresearchcapital` | `boards-api.greenhouse.io/v1/boards/towerresearchcapital/jobs` (91 筆). slug 不是 `towerresearch` | 入口 `200` | archived |
| TSMC | `https://careers.tsmc.com` | 自建 (SuccessFactors 系) | 會導向 `/en_US/careers`. 本輪 `curl` `200` 且標題是職缺站; 先前整站曾被 Cloudflare 擋, 若再出現 challenge 就改走桌面操作 (見 `_coverage_notes.md`) | 入口 `200` | active |
| Visa | `https://visa.wd5.myworkdayjobs.com/Visa` | Workday `visa` / `Visa` | CXS `POST https://visa.wd5.myworkdayjobs.com/wday/cxs/visa/Visa/jobs`, 先前已驗證可用. 本輪 `429` | 入口 `429` | active |
| Wise | `https://wise.jobs` | SmartRecruiters `wise` | `api.smartrecruiters.com/v1/companies/wise/postings` (本輪 `totalFound=399`). `jobs.smartrecruiters.com/wise` 會導向 `wise.jobs` | 入口與 API `200` | active |
| Workato | `https://www.workato.com/careers` | Greenhouse `workato` | `boards-api.greenhouse.io/v1/boards/workato/jobs` (50 筆) | 入口 `200` | active |
| YouTrip | `https://apply.workable.com/youtrip` | Workable `youtrip` | `apply.workable.com/api/v1/widget/accounts/youtrip` (55 筆) | 入口與 API `200` | active |
| Zscaler | `https://job-boards.greenhouse.io/zscaler` | Greenhouse `zscaler` | `boards-api.greenhouse.io/v1/boards/zscaler/jobs` | 入口 `200` | active |

## 未列進 `company.site`

這三家在職缺庫裡, 但沒有可驗證的官方職缺入口, 所以不寫進 `company.site`. 以後補到入口再加入.

| 公司 | 原因 | 庫 |
| --- | --- | --- |
| CarHarbor | 庫內 JD 寫明沒有公司連結或法人資訊, 公開搜尋也找不到官方職缺站 | active |
| Cettire | 找不到專用職缺站; 官網 `https://www.cettire.com/` 本輪 `403` | active |
| Xingyun (行云集团) | 官網 `https://www.xingyungroup.com/` 本輪 `200`, 但是介紹站, 不是職缺板. 公開資料只看到寄履歷到 HR, 沒有可掃的職缺列表 | active |

## 掃公司來源時

1. 先走本表的公開 API (Greenhouse, Ashby, SmartRecruiters, Workable, Rippling, Recruitee, Amazon JSON, Careers@Gov 的 GovTech 板). 篩新加坡 / APAC / Worldwide.
2. Workday CXS 若 `429`, 記錄阻擋, 不要連打, 改掃下一家.
3. Meta, Longbridge, TSMC (若再遇 Cloudflare), Sea, Shopify, ByteDance / TikTok, SuccessFactors / Eightfold / Oracle 等沒有穩定 JSON 的站, 能打開列表再解析就解析, 否則記在回報的阻擋清單, 需要時走 job-analyze 的桌面操作層.
4. 與 `job.site` 搜到的同一職缺, 用 URL / `job_post_id` / 同公司近似標題去重. 建檔時 `source` 仍依職缺所在平台 (Greenhouse, Ashby, MCF 等), 不要自創 `company-site` 欄位.
