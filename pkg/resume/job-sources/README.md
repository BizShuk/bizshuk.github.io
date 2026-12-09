# 求職來源目錄 (Job Sources Directory)

按國家整理`去哪裡找職缺`: 各國職缺網站, 當地科技 / 金融科技公司, 以及在該國有工程職缺的跨國公司. 目的是`換一個國家找工作時不漏掉來源`, 尤其是跨國公司: 它們在 [multinationals.md](multinationals.md) 只維護一份總表, 每個國家檔都從這份總表挑出有該國工程職缺的公司.

最後實測: 2026-12-09 (box 環境, `curl` + 公開 ATS API, 無瀏覽器, 無登入).

## 檔案

| 檔案 | 內容 | 維護方式 |
| --- | --- | --- |
| [README.md](README.md) | 本檔: 結構, 標記規則, 新增國家的步驟 | 結構變動時更新 |
| [multinationals.md](multinationals.md) | `跨國公司總表` (單一事實來源): 每家標 `跨國`, 附全球職缺入口, 以及 SG / TW / AU 等國家是否看到工程職缺 | 每新增一個國家就加一欄; 每次掃描更新格子 |
| [australia.md](australia.md) | 澳洲: 職缺網站, 澳洲本土公司, 在澳洲有工程職缺的跨國公司, 工作權 (482) | 澳洲掃描後更新 |

## 與 job-discover 的分工

| 清單 | 角色 |
| --- | --- |
| `.agents/skills/job-discover/references/job.site` | 新加坡職缺網站的`掃描輸入` (腳本讀的一行一個 URL) |
| `.agents/skills/job-discover/references/company.site` | 目標公司職缺站的`掃描輸入`; 各公司 ATS 與 API 細節在同目錄 `companies.md` |
| `pkg/resume/job-sources/` (本目錄) | `按國家的來源目錄`, 給人看與規劃用: 有哪些網站, 哪些本土公司, 哪些跨國公司在該國招工程師, 工作權怎麼處理 |

本目錄不取代 `job.site` / `company.site`. 要把某個國家的來源交給腳本掃時, 從本目錄挑 URL 加進掃描清單; 已在 `companies.md` 有 ATS / API 紀錄的公司, 本目錄只連過去, 不重寫 API 細節.

## 標記規則

- `跨國`: 跨國公司. 只在 [multinationals.md](multinationals.md) 維護, 國家檔引用它.
- 國家欄位 (例如 `SG`, `TW`, `AU`):
  - `✓` = 本輪在官方職缺站或官方 ATS 公開 API 看到該國的工程職缺 (職稱含 engineer / developer, 且地點在該國).
  - `✓*` = 看到該國職缺且職稱含 engineer / developer, 但不是產品軟體工程 (例如 Solutions Architect, Applied AI, Forward Deployed, Support, Sales Engineer).
  - `—` = 本輪沒看到. `—` 不代表該公司在該國沒有工程團隊, 只代表這次檢查沒看到.
- `本輪`: URL 或職缺的檢查日期. 職缺會上下架, 過一段時間要重測.
- `存取`: `200` 正常; `403` / `429` / `400` / `406` 多半是擋非瀏覽器請求, URL 仍是官方入口, 需要時走桌面操作; `Incapsula` 等表示回傳的是挑戰頁.

## 不杜撰

- 只寫實際打開確認過的 URL 與職缺. 找不到官方職缺入口的公司不列 URL, 或註明只確認到哪一層.
- 國家欄只依本輪看到的職缺標記, 不依`印象中有辦公室`標記.
- 簽證擔保: 只有職缺原文或官方名單寫明時才標, 否則不標.

## 新增一個國家

1. 複製 [australia.md](australia.md) 的章節結構成 `<country>.md` (例如 `japan.md`, `united-kingdom.md`), 國家名稱用英文小寫.
2. `職缺網站`: 找該國主要綜合求職網站, LinkedIn 該國站, Indeed 該國站, 政府求職網站, 科技 / 新創專門站. 每個 URL 用 `curl -sL -o /dev/null -w "%{http_code} %{url_effective}"` 確認; `404` 要換掉或刪掉, `403` 可保留但註明.
3. `跨國公司`: 打開 [multinationals.md](multinationals.md), 加一欄該國代碼. 逐家用官方職缺站或 ATS API 查該國工程職缺 (Greenhouse `boards-api.greenhouse.io/v1/boards/<slug>/jobs`, Ashby `api.ashbyhq.com/posting-api/job-board/<slug>`, Lever `api.lever.co/v0/postings/<slug>?mode=json`, SmartRecruiters `api.smartrecruiters.com/v1/companies/<X>/postings?country=<cc>`, Workday CXS, Amazon `amazon.jobs/en/search.json?normalized_country_code[]=<CCC>`), 依標記規則填 `✓` / `✓*` / `—`. 發現總表沒有的跨國公司就加一列.
4. `本土公司`: 列該國本土科技 / 金融科技 / 銀行科技團隊的官方職缺入口. 若該本土公司也在其他國家招工程師, 同時加進 `multinationals.md` 並標 `跨國`.
5. `工作權`: 寫使用者在該國的工作權狀態與主要雇主擔保簽證, 以及哪些網站或關鍵字能找擔保職缺. 只寫查證過的官方資訊.
6. 更新本檔`檔案`表, commit 相關檔案後推上 master.
