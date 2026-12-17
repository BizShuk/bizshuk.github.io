---
name: job-discover
description: Use when the user wants to find new job openings that match the resume, not analyze one they already have - triggers on "find jobs", "explore jobs", "discover jobs", "search job sites", "有什麼新職缺", "幫我找職缺", "找符合的職缺", "掃一輪職缺網站", "job-discover", "sweep the job boards", "update the JD library with new postings", and on a periodic request to refresh pkg/resume/jd/. Searches the sites in job-discover/references/job.site, the company careers pages in job-discover/references/company.site, and the user's Gmail label Work/job, drops what the library already has, scores the rest against Resume.html, and writes matches into pkg/resume/jd/ through job-analyze. Also triggers on 'scan my job emails', 'Gmail job alerts', '掃工作信', '看 job mail'.
metadata:
    source: https://github.com/BizShuk/bizshuk.github.io
---

# Job Discover

## Overview

從 [job.site](references/job.site) 列出的職缺網站, [company.site](references/company.site) 列出的目標公司職缺站, 以及使用者 Gmail 的 `Work/job` 標籤 (職缺通知與招募信) 找新職缺, 與庫內比對去重, 用 [Resume.html](../../../pkg/resume/Resume.html) 評分, 達門檻者`交給 job-analyze 建檔`. 本 skill 只負責`找與篩`, 建檔格式, 評分尺度, 索引同步, 封存都屬 [job-analyze](../job-analyze/SKILL.md), 不在這裡重寫.

| 做什麼 | 誰負責 |
| --- | --- |
| 搜尋各網站, 目標公司職缺站, 與 Gmail `Work/job`, 去重, 初篩, 讀全文, 判斷匹配 | `job-discover` (本檔) |
| 建 JD 檔, 評分區間, 排序總表, 投遞追蹤, 封存 | `job-analyze` |
| 投遞, 求職信 | 不屬於本 skill |

`不適用`: 使用者已貼 URL 或 JD 全文 (直接用 `job-analyze`), 評估某一份職缺值不值得 (`job-analyze` 完整分析).

## Non-Negotiables

- `repo 根目錄` = 本檔往上三層 (`.agents/skills/job-discover/` 的 `../../..`). `pkg/resume/jd/` 與 `Resume.html` 不存在就回報 `ERROR: repo not found: <path>` 並停止, 不建檔, 不改寫到其他位置.
- `先讀 [jd/index.html](../../../pkg/resume/jd/index.html)` 與 [_coverage_notes.html](../../../pkg/resume/jd/_coverage_notes.html). 前者是 schema, 評分區間, 排序總表的單一事實來源; 後者記錄各公司已知阻擋與管道. 不憑本檔記憶的欄位值硬寫, 不新增欄位.
- `不得杜撰`: JD 只寫原文有的內容; 匹配判斷只引用 `Resume.html` 有的事實. 抓不到全文的職缺不建檔, 只列在回報的`未建檔`清單, 不用搜尋摘要補齊要求.
- `不繞過`: 網站回 403, bot check, 要求登入時, 記錄為阻擋並換下一個來源. 不偽造登入, 不用站內非公開 API, 不代填帳密. 需要使用者登入的網站交給 `job-analyze` 的桌面操作層, 由使用者處理登入.
- `不碰投遞`: 本 skill 不送出任何申請, 不寄訊息. 建檔時 `status: not_applied`.
- `Gmail 只讀`: 搜尋與讀信只用 `list_labels`, `search_emails`, `read_email`, `get_thread`. 不寄信, 不建草稿, 不改標籤, 不刪, 不標記垃圾信.
- `分數不放水`: 分數是履歷對硬性要求的覆蓋率 (見 job-analyze `Scoring`), 不因為職缺剛好符合搜尋詞或公司有名而加分.
- `格式`: 不使用粗體, 一律 backtick 強調; 半形標點.

## Profile Hard Rules (比對時一律遵守)

這些來自使用者的既定限制, 評分與寫`符合的部分`時不得越線:

| 規則 | 做法 |
| --- | --- |
| 工作權 | 新加坡 PR, 新加坡職缺不需簽證與擔保; 其他國家職缺要求當地工作權時, 標為地點缺口, 不當成已滿足 |
| Kubernetes, Terraform | 只算`部署使用`, 沒有叢集擁有權. JD 要求 cluster operation, 自建 control plane, IaC 模組設計為主時, 算部分覆蓋 |
| Python | 履歷的 Python 是腳本與簡單功能測試, 評分與敘事都不得寫成生產主力. 通用的 Python 要求算命中, 完整給分, 例如 `strong Python`, `Python development experience`, `3+ years Python`. 高效能或優化 Python 是部分扣分, 該條目給 `60%` 覆蓋. 具名函式庫或框架 (pandas / NumPy 數值計算, `Django`, `FastAPI`, `PyTorch`, `scikit-learn` 等) 仍算缺口. (2026-12-07 修訂) |
| 履歷未列的語言 | 履歷已列的語言 (Golang, Java, JavaScript, Bash, SQL, Node.js, PHP, Perl, Lua) 完整給分. 履歷未列的語言 (Rust, Kotlin, Scala, C#, TypeScript, Ruby, C++ 等), 只要 JD 沒設為硬性限制, 也沒綁定特定領域或用法, 該語言條目給 `80%` 覆蓋; 只列在加分項同樣 `80%`. 例外: 量化或交易公司 (Squarepoint, Jump, Optiver, Citadel, HRT 等) 的加分項 C++ 或 Rust 只給 `60%` (必要項不適用). `strong` / `expert` / `精通`, 以及語言出現在職稱裡, 都不算硬性限制, 仍依上述規則給 `80%` (或交易公司加分項 C++ / Rust 的 `60%`). 硬性限制只在有明示門檻時成立, 例如 `4+ years C++`; 綁定特定領域或用法仍算缺口, 例如低延遲 C++, kdb+/q, 具名函式庫或框架. Kubernetes 與 Terraform 維持 deploy-only, 不適用 80%. 只改評分, 不改敘事, 不得宣稱沒有的經驗. (2026-12-07 修訂) |
| 不得宣稱的領域 | Crossplane, X509, payment scheme / APM, card issuing, clearing, Temporal / DBOS, core banking. JD 硬性要求這些時, 在`不符合的部分`明寫為缺口, 不用相鄰經驗頂替成`命中` |
| 主力 | Go (Kitex/gRPC), Java (Spring), 錢包與支付資料層, 資料中心遷移與合規, 分片與高併發 (萬至百萬 QPS), 99.99% SLO, 容量規劃, 技術面試與團隊管理 |
| 數字 | 只用 `Resume.html` 內已有的數字 (12+ 年, 約 100 位面試, 5M QPS, 99.99%, 2x 壓測, 50% 擴容, 管 5 人) |

## Workflow

1. `前置檢查`: 確認 repo 路徑, 讀 `job.site`, `company.site`, `Resume.html`, `jd/index.html`, `_coverage_notes.html`. `job.site` 是職缺網站來源清單的單一事實來源, `company.site` 是目標公司職缺站清單的單一事實來源, 清單變動時以它們為準, 並分別更新 [references/sites.md](references/sites.md) 與 [references/companies.md](references/companies.md) 的狀態表. 若這次要掃 Gmail, 一併讀下節 `Gmail source`.
2. `建搜尋詞`: 預設詞組在 `scripts/discover.py` 的 `DEFAULT_QUERIES` (senior backend engineer, tech lead, engineering manager, staff engineer, software architect, payments engineer, platform engineer, distributed systems, golang 等). 使用者給了方向 (如 `只看支付`, `只看 EM`) 就用 `--query` 覆蓋. 地點固定新加坡, 遠端職缺只收 Worldwide / APAC / Singapore 可應徵者.
3. `搜尋 + 去重 + 初篩`: 跑腳本掃 `job.site` 裡已接上的來源, 並依 [references/companies.md](references/companies.md) 掃 `company.site` 的公司職缺站, 見下節. 要做的事: 各來源搜尋, 標題初篩 (資深以上且領域相關, 排除初階, 前端, 行動端, QA, .NET, C++/嵌入式 等), 排除仲介代貼, 與庫內 (含 `archived/`) 以 URL, `job_post_id`, 同公司近似標題去重, 依標題算 `pre_score` 排序. `pre_score` 只是讀全文的優先序, `不是`匹配分數.
4. `讀全文`: 取 `pre_score` 前 15-25 筆, 用 `discover.py fetch <url>` 取全文. 取不到全文的記入 `未建檔`. 發佈超過 `30 天` 或已過 `expiry` 的略過.
5. `匹配判斷`: 逐筆依 job-analyze 的 `Scoring` 與 jd/README 的 `分數的意義` 區間, 對照 Profile Hard Rules 給分. 給分後在 README 排序總表找上下鄰居確認相對位置, 與庫內同類職缺比較.
6. `門檻`:

    | 分數 | 處理 |
    | --- | --- |
    | `65` 以上 | 建檔 (交給 job-analyze) |
    | `50 - 64` | 只列在回報, 註明結構性缺口, 使用者要才建檔 |
    | `50` 以下 | 不建檔, 不列細節 |

    每次最多建 `10` 檔, 超過的依分數取高者, 其餘列在回報. 同公司多職級時依 jd/README `同一份 JD 的多職級版本` 處理.
7. `建檔`: 對每個達標職缺依 job-analyze 的 Workflow 步驟 3-4, 8 執行 (即 `只建檔評分` 模式; 使用者說要完整分析的才跑 5-7). 要點:
    - 路徑 `pkg/resume/jd/<company>/<title_slug>.<team_or_domain>.html`, 全小寫加底線.
    - front matter: `status: not_applied`, `status_updated`, `fetched`, `created` 都是今天; `url` 填原始連結; `job_post_id` 用來源的 ID (MCF 的 `MCF-...`, LinkedIn 數字 ID, Built In 數字 ID); 沒有的欄位寫 `null`.
    - `source`: MyCareersFuture 寫 `mycareersfuture`; Greenhouse / Ashby 寫 `greenhouse` / `ashby`; Built In 沿用庫內既有的 `builtin`; LinkedIn, Remotive 與其他寫 `direct`. 列舉值以 README Schema 為準.
    - `posted`, `expiry`, `min_years`, `education` 以原文為準, 沒有就 `null`.
    - 公司資料夾已存在就放進去; 不存在才建.
    - 本文區塊順序與樣板見 [template](../job-analyze/template.md).
8. `同步索引`: 排序總表依分數降冪插入 (狀態圖示 ⬜), 更新檔數與 `最近一次蒐集` 日期; 有缺口分析的加 `+缺口分析`. 執行 `python3 pkg/resume/scripts/build_jd_index.py` 重新生成 `pkg/resume/jd/index.html` (暖紙色卡片表格, 含地點 / 職級 `Staff`/`Senior`/`Junior` / 狀態 `已投遞`/`已關閉`/`面試中`/`面試結果` / 公司篩選與狀態切換; 若有公司子頁 `pkg/resume/jd/<company>/index.html` 亦需維持同款表格樣式與四維篩選器). 在 `_coverage_notes.html` 記下本次掃過的來源, 阻擋狀況與新增檔數. 最後跑 job-analyze 的 `Archive Sweep`.
9. `提交`: 使用者偏好直接提交到 master, 不開 PR. commit 只含本次新增或修改的 JD 檔, README, `_coverage_notes.html`. 訊息格式: `jd: discover YYYY-MM-DD add N postings (sources: ...)`.
10. `回報`: 見下節.

## Running the search

```bash
S=.agents/skills/job-discover/scripts/discover.py
python3 $S known                                  # 庫內索引筆數, 確認去重基準
python3 $S search > /tmp/cands.jsonl              # 全部網站來源, 預設詞組, 約 2 分鐘
python3 $S search --sources mcf,linkedin --query "engineering manager payments" --limit 50
python3 $S fetch "<url or MCF uuid>"              # 取單筆全文; 追蹤連結會先解析最終 URL
python3 $S resolve "<tracking url>"               # 只展開重新導向, 印 START / REDIRECT / FINAL
python3 $S extract-urls < email.html              # 從信件 HTML 或內文抽出 http(s) 連結
```

- 標準輸出每行一筆 JSON: `source`, `source_site`, `id`, `title`, `company`, `location`, `posted`, `url`, `pre_score`, `same_company_in_library`. 統計 (原始筆數, 各篩選層丟掉幾筆) 在 stderr.
- `same_company_in_library` 列出庫內同公司的職缺標題: 同公司已有近似職缺時, 依多職級與合併規則處理, 不要建重複檔.
- LinkedIn 訪客 API 偶爾回 429, 腳本會退避重試; 還是失敗就少跑幾個詞再試, 不要加速硬打.
- 只用標準函式庫, 不需安裝. 需要不同來源時改 `--sources` (`mcf`, `linkedin`, `builtin`, `remotive`).

各網站的實測方法與限制見 [references/sites.md](references/sites.md).

## Company careers source (`company.site`)

`job.site` 是聚合職缺站, `company.site` 是職缺庫裡各目標公司的官方職缺入口, 用來補聚合站漏掉或延遲的職缺. 兩份清單都要掃, 不是只在使用者點名某家公司時才看公司站.

`做法`:

1. 讀 [company.site](references/company.site) 與 [references/companies.md](references/companies.md). 後者有每家公司的 ATS 類型, API, 與本輪實測.
2. 先走有公開 JSON 的板: Greenhouse `boards-api.greenhouse.io/v1/boards/<slug>/jobs?content=true`, Ashby `api.ashbyhq.com/posting-api/job-board/<slug>`, SmartRecruiters `api.smartrecruiters.com/v1/companies/<X>/postings`, Workable `apply.workable.com/api/v1/widget/accounts/<slug>`, Rippling `ats.rippling.com/api/v2/board/<slug>/jobs`, Recruitee `<host>/api/offers`, Amazon `www.amazon.jobs/en/search.json`, 以及 GovTech 的 Greenhouse `govtech` 板. 查詢細節與 slug 以 `companies.md` 為準, 不要猜板名 (例如 Squarepoint 是 `squarepointcapital`, SHIELD 是 Workable `shield-1`, 不是 Ashby `shield`).
3. Workday CXS 依 `companies.md` 的路徑查, 遇到 `429` 就記錄並換下一家, 不要連打.
4. 沒有穩定 JSON 的站 (Meta, Longbridge 在非瀏覽器被擋, Sea, Shopify, ByteDance / TikTok, SuccessFactors, Eightfold, Oracle Cloud 等) 能解析列表就解析, 否則列入回報的阻擋清單, 需要時走 job-analyze 的桌面操作層.
5. 只收 Worldwide / APAC / Singapore 可應徵者. 之後與網站搜尋走同一條路: 去重, 標題初篩, `fetch` 全文, 評分, 門檻. 建檔時 `source` 仍依職缺所在平台, 不要自創 `company-site` 欄位.

`discover.py` 目前只接上 `job.site` 裡的 `mcf`, `linkedin`, `builtin`, `remotive`. 掃公司站時依本節與 `companies.md` 直接查各 ATS, 新的穩定來源再補進腳本.

## Gmail source (`Work/job`)

職缺通知與招募信是網站搜尋的補充來源, 不是取代. 預設查最近 `30 天` (`newer_than:30d`), 使用者另指定期間則依指定.

`標籤`: 使用者 Gmail 的實際名稱是 `Work/job` (巢狀在 `Work` 底下, 實測 label id `Label_6126934370334071579`). 查詢時兩種寫法都試: `label:"Work/job"` 與 `label:Work-job` (Gmail 會把 `/` 收成 `-`). 用 MCP 時也可把 id 放進 `search_emails` 的 `labelIds`. 先 `list_labels` 確認名稱, 不要假設 id 永遠不變.

`工具` (Gmail MCP, 只讀):

1. `list_labels` 確認 `Work/job`.
2. `search_emails`, query 例如 `label:"Work/job" newer_than:30d`, `maxResults` 25, 用 `nextPageToken` 翻頁.
3. 職缺通知或招募信用 `read_email` (`messageFormat: FULL_CONTENT`) 取 `htmlBody`, 因為純文字常會丢掉 `href`. 執行緒才用 `get_thread`.

`要讀的信`: LinkedIn Job Alerts, Built In 配對信, Google Careers 配對, 雇主職缺通知 (例如 Standard Chartered jobs2web), 以及招募員主動來的信.

`略過, 不當新職缺`: 投遞回條 (`thank you for applying`), 面試行程確認, 評測 / HackerRank 邀請, Jobstreet / SEEK / FlexJobs / Remote Jobs Finder 行銷信, Exponent 面試題電子報. 這些最多在回報裡一句帶過.

`抽連結`: 從 `htmlBody` (兼內文) 抽出 `http(s)` 與 `href`. 常見包裝:

- LinkedIn: `https://www.linkedin.com/comm/jobs/view/<id>/...`, 改寫成 `https://www.linkedin.com/jobs/view/<id>` 再 `fetch`.
- Built In: AWS 追蹤網址 `awstrack.me/L0/https:%2F%2Fbuiltin.com%2Fjob%2F...`, 先 URL-decode 出 `https://builtin.com/job/<slug>/<id>`, 或對原追蹤網址跑 `resolve`.
- 雇主職缺站直連 (例如 `jobs.standardchartered.com/job/.../<reqid>-en_GB`).

`後續`: 解析後的 URL 與網站搜尋走同一條路: 去重, 標題初篩, `fetch` 全文, 評分, 門檻. 建檔時 `source` 仍依職缺所在平台 (LinkedIn 寫 `direct`, Built In 寫 `builtin`, MCF 寫 `mycareersfuture`), 不要自創 `gmail` 欄位. 回報時附上來源信件的日期與主旨.

## Reply to the user

三段, 不在對話貼整份 JD:

1. `結論`: 掃了哪些來源, 原始筆數, 去重與初篩後筆數, 讀了幾份全文, 建檔幾份.
2. `新建檔` 表: 分數, 職缺, 公司, 檔案絕對路徑, 一句話原因 (符合什麼, 最大缺口什麼). 另列 `50 - 64` 的拉伸型, 以及 `未建檔` (抓不到全文或阻擋) 清單.
3. `最優先的一個動作`: 例如 `分數最高的一檔, 投遞前必問是什麼`.

最後附阻擋與失敗的來源 (哪個網站, 什麼錯誤), 讓使用者知道哪些需要登入或手動處理.

## Common Mistakes

- `把 pre_score 當匹配分`: 它只看標題, 讀全文後才能評分.
- `只搜一個詞`: MyCareersFuture 是全詞比對, `senior backend engineer` 會漏掉 `Backend Engineer`; 多跑幾個詞.
- `只靠標題去重`: LinkedIn 與 MCF 的標題會和庫內不同, 同一份職缺要用公司加內容判斷, `same_company_in_library` 有提示就開檔比對.
- `收仲介代貼`: 庫的慣例不收. 腳本已排除常見仲介, 沒擋到的 (公司名看不出仲介) 讀全文時補擋.
- `海外職缺當成不需簽證`: PR 只涵蓋新加坡.
- `只建檔不同步索引`: 排序總表, 檔數, 蒐集日期, `pkg/resume/jd/index.html` (`build_jd_index.py`), 與 `_coverage_notes.html` 都要同步.
- `把通用 Python 要求當成缺口`: `strong Python` 或 `3+ years Python` 算命中, 不得因此壓分. 高效能或優化 Python 只給 `60%`, 不能整條當缺口, 也不能當成已滿足; `FastAPI` / `Django`, pandas / NumPy, ML 函式庫仍是缺口.
- `把非硬性的非履歷語言整條當缺口`: 履歷未列的語言若只在加分項, 或硬性要求寫成或條件 / `such as`, 給 `80%` 覆蓋 (量化或交易公司的加分項 C++ / Rust 給 `60%`). `strong` / `expert` / `精通` 或職稱裡的語言都不算硬性限制. 反過來, 只有明示門檻 (`4+ years C++`), 或綁定領域或用法 (低延遲 C++, kdb+/q, 具名函式庫或框架) 才是缺口, Kubernetes 與 Terraform 不適用.
- `把相鄰經驗寫成命中`: payment scheme, card issuing, clearing 這類只能寫缺口.
- `只讀信件純文字`: LinkedIn / Built In 通知的職缺連結在 `href` 裡, 要用 `FULL_CONTENT` 的 `htmlBody`.
- `把投遞回條當新職缺`: 已投的確認信不要再建成 `not_applied`.
- `改到 Gmail 標籤`: 本來源是只讀, 掃完也不要幫信件加標或封存.
- `只掃 job.site, 不掃公司站`: `company.site` 是預設來源, 不是使用者點名公司才用. 聚合站會漏掉或延遲公司官網職缺.
- `用錯 ATS 板名`: 以 `companies.md` 的 slug 為準. 不要把 Ashby `shield` 當成 SHIELD, 也不要把 NTT Limited 的職缺當成 NTT DATA.
