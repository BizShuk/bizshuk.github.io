---
name: job-analyze
description: Use when a job URL or job description is pasted, linked, or fetched and should be recorded, scored against the resume, and analyzed for role value, opportunities, and roadmap - triggers on "note this JD", "evaluate this job", "analyze this job", "job-analyze", "這個職缺適合嗎", "這個職缺值得嗎", "匹配度", "幫我評估這份 JD", "分析這個角色", "職涯路線圖", "roadmap for this role", "cover letter", "coverletter", "求職信", "客製化履歷", "tailor resume for this job", "customize resume", on re-scoring existing JD files after Resume.html changes, and on any write into pkg/resume/jd/.
metadata:
    source: https://github.com/BizShuk/bizshuk.github.io
---

# Job Analyze

## Overview

把一個職缺連結或 JD 全文收進 [pkg/resume/jd/](../../../pkg/resume/jd/) 職缺庫, 並回答兩個問題:

| 問題 | 產出 | 區塊 |
| --- | --- | --- |
| `我夠不夠格` | 格式化 JD, 匹配度分數, 缺口分析 | `評估摘要`, `缺口分析` |
| `這個位子值不值得坐, 坐上去之後去哪` | 角色評估, 機會, 路線圖 | `角色評估`, `機會`, `路線圖` |

`核心原則`:

- 分數是`履歷對 JD 硬性要求的覆蓋率`, 不是`錄取機率`. 兩者混淆會讓整個庫失去可比性, 因為覆蓋率可查證, 錄取機率不可.
- 匹配度與角色價值`分開判斷`. 一個 `85` 分的職缺可能是職涯死路, 一個 `55` 分的職缺可能是最好的跳板.

## Modes

| 模式 | 觸發 | 執行步驟 |
| --- | --- | --- |
| `完整分析` (預設) | 貼上 URL 或 JD, 問值不值得, 要機會或路線圖 | 全部 |
| `只建檔評分` | 明說只記錄, 或 `Resume.html` 更新後重算既有檔案分數 | 跳過步驟 5-7 |
| `只分析不建檔` | 明說不要寫入職缺庫 | 跳過步驟 2-4, 8, 9; 三個分析區塊直接輸出在對話 |
| `客製化` | 要求針對某份 JD 寫 cover letter 或客製化履歷 | JD 未入庫先跑 `只建檔評分`, 再依 `Customize` 章節 |

`不適用`: 面試題庫 (屬 `docs/interview/`), 主履歷改寫 (屬 `Resume.html`, 客製化版本`不得`回寫主稿).

## Non-Negotiables

- `輸出根目錄固定`: `~/projects/product/bizshuk.github.io/pkg/resume/jd/<company>/`. 動手前先檢查 `~/projects/product/bizshuk.github.io` 存在; 不存在就回報 `ERROR: repo not found: <path>` 並`立即停止`, 不建檔, 不改寫到其他位置, 不自行建立目錄.
- `先讀 [jd/index.html](../../../pkg/resume/jd/index.html)` 再動筆. 它是 schema, 評分基準與特例規則的單一事實來源, 且會演進; 不要憑本檔記憶的欄位值硬寫.
- `建立時間`: 每份 JD 的 front matter 必有 `created: YYYY-MM-DD`, 建檔當天寫入, 之後重抓或重評分`不得改動`. 舊檔缺 `created` 時以 `fetched` 值補上.
- `不得杜撰要求`. 只寫 JD 原文有的內容. 抓取被阻擋而使用者只給了片段時, 標明來源為人工貼入, 不要用搜尋引擎摘要補齊要求條目.
- `必寫不符合的部分`. 只列符合項的評估等於沒有評估; 缺口是這個庫的核心產出.
- `分數要與鄰居對齊`. 給分後在排序總表找上下各一檔, 確認相對位置說得通, 再定案.
- `證據分級`: 每個角色判斷標注來源 - `原文` (JD 明寫), `推論` (由 JD 用詞, 職級, 團隊位置推得), `外部` (公司公告, 財報, 新聞, 需附連結). 不得把推論寫成事實.
- `必寫風險`: 只講機會的分析是廣告. `角色評估` 一定要有 `風險與紅旗` 一項, 即使結論是`未發現`.
- `路線圖要可執行`: 每一步有動作與時間窗, 不寫`提升領導力`這類無法驗收的句子.
- `重複職缺合併 (Merge on Duplicate)`: 若職缺已在庫內 (相同 URL, job_post_id, 或同公司同職務), 不得建立重複檔案; 一律就地合併更新 (merge in-place), 保留原始 `created` 日期, 更新 `status`, `status_updated`, `fetched`, 補齊分析區塊並同步 `index.html` 索引.
- `格式`: 不使用粗體, 一律 backtick 強調; 半形標點; Mermaid 邊線文字加雙引號.

## Workflow

1. `前置檢查`: `test -d ~/projects/product/bizshuk.github.io`, 失敗即報錯停止. 職缺已在庫內則進入合併模式 (merge in-place), 不另立新檔.
2. `取得全文`: 先查 [_coverage_notes.html](../../../pkg/resume/jd/_coverage_notes.html) 該公司已知的可行管道, 再依下列三層由上往下, 前一層失敗才換. 各層的端點, 指令與操作細節見 [references/access.md](references/access.md).
    1. `公開抓取`: 雇主 ATS 或職缺平台的公開 API, 或直接抓頁面.
    2. `桌面操作`: 被擋 (bot check, 4xx) 時, 以桌面操作在使用者的真實瀏覽器開啟頁面, 處理登入, 驗證或彈窗, 以截圖讀取內文.
    3. `人工貼入`: 以上皆失敗才請使用者貼全文, 來源標明人工貼入.

    任一層被阻擋時, 於 `_coverage_notes.html` 記下該公司的阻擋狀況, 可行管道與已補檔數.
3. `建檔 / 合併`: 路徑 `~/projects/product/bizshuk.github.io/pkg/resume/jd/<company>/<title_slug>.<team_or_domain>.html`, 全小寫加底線. 既有檔案保留原始 `created` 日期並就地覆蓋合併; 新檔寫入今日 `created`. front matter 欄位與列舉值以 README 的 `資料欄位 (Schema)` 表為準, 未載明一律 `null`, 不要以 `0` 或空字串冒充. 本文區塊順序固定, 見 [template.md](template.md).
4. `評分`: 逐條比對硬性要求, 再以加分要求與領域相鄰度調整, 對照 README 的 `分數的意義` 區間表. 觸發條件成立時寫 `缺口分析`.
5. `角色評估`: 依 `Role Assessment` 六個面向逐項判斷.
6. `機會`: 依 `Opportunities` 四類找出這個角色能打開的東西.
7. `路線圖`: 依 `Roadmap` 四個階段寫行動. 對位敘事若因分析結果改變主軸, 一併修訂.
8. `更新索引`: 排序總表插入到正確分數位置 (降冪), 首欄放 `status` 對應的狀態圖示 (圖例見 jd/index.html); `status` 變更時同步該列圖示與`投遞追蹤`表, 更新檔數與`最近一次蒐集`日期; 有寫缺口分析則加入缺口分析清單並在總表列標記 `+缺口分析`.
9. `封存過期職缺`: 見 `Archive Sweep`.
10. `回覆使用者`: 給三行結論 - `值不值得投` (含分數), `最大機會`, `最優先的一個動作`; 接著`一定要列出檔案路徑`: 本次建立或更新的 JD 檔絕對路徑, 以及本次封存的檔案 (`原路徑 -> 新路徑`, 沒有則寫 `封存: 無`). `只分析不建檔` 模式路徑一行寫 `未建檔`. 細節留在檔案.

## Scoring

分數來自硬性要求的逐條覆蓋, 常見的判定陷阱:

| 情境 | 判法 |
| --- | --- |
| 年資達標但領域不同 | 算部分覆蓋. 年資是門檻, 不是覆蓋率 |
| 能力有但只在個人專案 | 算`舉證缺口`, 扣分低於`能力缺口`, 但必須在`不符合的部分`明講規模落差 |
| 職級跨越兩級以上 (如 Tech Lead 對 Principal) | 這是`結構性缺口`, 壓進 `50-64` 區間, 不因其他條目全中而拉高 |
| 台灣職缺 | `不`因地點折抵分數, 但搬遷與再任前提寫進`我的對位敘事` |
| 同雇主多職級掛同一份 JD | 投薪幅高的那一檔, 低薪版不提高錄取率只壓低錨點 |
| 履歷有相鄰工具經驗 (EFK vs DataDog) | 算命中, 於面試準備註明等價概念即可 |
| Python (履歷只有腳本與簡單功能測試) | 通用 Python 要求 (`strong Python`, `Python development experience`, `3+ years Python` 等) 算命中, 完整給分; 敘事不得寫成生產主力. 高效能或優化 Python 是部分扣分: 該條目給 `60%` 覆蓋, 不是整條缺口. 具名函式庫或框架 (pandas / NumPy 數值計算, `Django`, `FastAPI`, `PyTorch`, `scikit-learn` 等) 仍算缺口. (2026-12-07 修訂) |
| 履歷未列的程式語言 (Rust, Kotlin, Scala, C#, TypeScript, Ruby, C++, Swift 等) | 履歷已列的語言 (Golang, Java, JavaScript, Bash, SQL, Node.js, PHP, Perl, Lua) 該條目完整給分. 履歷未列的語言, 只要 JD 沒把它設為硬性限制, 也沒綁定特定領域或用法, 該語言條目給 `80%` 覆蓋; 只列在加分項 (nice-to-have / preferred) 同樣給 `80%`. 例外: 量化或交易公司 (Squarepoint, Jump, Optiver, Citadel, HRT 等) 的加分項 C++ 或 Rust 只給 `60%`, 因為門檻較高 (必要項不適用此例外). `strong` / `expert` / `精通`, 以及語言出現在職稱裡, 都不算硬性限制, 仍依上述規則給 `80%` (或交易公司加分項 C++ / Rust 的 `60%`). 硬性限制只在有明示門檻時成立, 例如 `4+ years C++`; 綁定特定領域或用法仍算缺口, 例如低延遲 C++, kdb+/q, 具名函式庫或框架. Kubernetes 與 Terraform 維持 deploy-only, 不適用 80%. 只改評分, 不改敘事, 不得宣稱沒有的經驗. (2026-12-07 修訂) |

## Gap Analysis

缺口分析是`選備`, 但出現以下任一情況時應內嵌:

- 分數落在 `50-64` (有結構性缺口, 需要說明缺什麼與值不值得轉向)
- 該檔代表一條`新軌道` (客戶面向, 商業策略, 低延遲交易等), 值得留下判斷依據

固定回答四個問題: `缺什麼` (表格: 缺口 / 類型 / 補法 / 可補期), `缺了會怎樣`, `怎麼補` (指出最高槓桿的單一動作), `值不值得轉向`.

缺口類型只有四種: `舉證`, `技能`, `工具`, `規模 / 職級`. 分類本身就是資訊 - 舉證缺口是短期可補的, 職級缺口不是.

## Role Assessment

| 面向 | 要回答的問題 | 常見訊號 |
| --- | --- | --- |
| `真實職級` | 標題與職責描述的 scope 是否一致? | 標題 Lead 但職責全是實作 = 資深 IC; 寫 `set direction for org` = 高於標題 |
| `影響範圍 (Scope)` | 影響一個服務, 一個團隊, 一條產品線, 還是全公司? | 使用者數, 跨團隊字眼, 匯報對象層級 |
| `組織位置` | 成本中心還是營收中心? 新建團隊還是維運既有系統? | `greenfield`, `build from zero`, `modernize`, `migrate` |
| `業務壓力` | 這個職缺為什麼現在開? | 新市場, 新法規, 產品上線, 補離職, 組織重整 |
| `成長天花板` | 這個位子往上一級是什麼, 內部有沒有路? | 團隊規模, 是否有 Staff/Principal 或 Director 層 |
| `風險與紅旗` | 什麼會讓這份工作變差? | 職責過多 (一人抵三職), JD 貼錯段落, 反覆重開, 團隊剛經歷裁員 |

結論以一句 `角色本質` 收尾, 例如 `掛 Manager 標題的平台救火隊, 真實 scope 為單一系統`.

## Opportunities

四類各找最多兩點, 找不到就寫`無`, 不湊數:

- `能力資產`: 做完這份工作後, 履歷上會多出什麼`可舉證`的東西 (規模, 領域, 職級).
- `軌道轉換`: 是否打開新軌道 (客戶面向, 管理, AI 平台, 特定產業), 對照 [jd/index.html](../../../pkg/resume/jd/index.html) 的軌道與庫內相鄰職缺.
- `市場訊號`: 這類職缺在庫內與市場上是變多還是變少, 可附上庫內同類檔數.
- `槓桿與網絡`: 雇主品牌, 內部轉調機會, 接觸的人脈層級.

## Roadmap

四個階段, 每階段 2-4 項 `動作 + 時間窗 + 驗收`:

| 階段 | 時間窗 | 內容重心 |
| --- | --- | --- |
| `投遞前` | 0-2 週 | 補舉證缺口, 履歷調整, 內推, `投遞前必問`的答案 |
| `面試` | 2-6 週 | 預期考題類型, 要準備的故事, 要反問的問題 |
| `到職 90 天` | 入職後 | 30/60/90 天各一個可交付的成果, 對準`業務壓力`那一項 |
| `1-3 年` | 長期 | 這個角色通往的下一個位子, 以及到那裡需要累積的證據 |

`1-3 年` 階段附一張 Mermaid 路徑圖, 標出`現在 → 本職缺 → 下一步 (最多兩條分支)`.

## Customize

針對`一份已入庫的 JD` 產出客製化的 cover letter 與履歷. 兩者都是`JD 要求 -> 履歷證據`的對位, 事實與 JD 檔的`我的對位敘事`, `缺口分析`一致.

### JD Gate

使用者必須明確給出 JD: 貼上全文, 可抓到全文的 URL, 或 `pkg/resume/jd/` 下能唯一對應的檔案 (`公司 + 職稱`對應多檔時列出候選並停止). 沒有就只回覆以下訊息並停止, 不寫通用信, 不自行挑 JD:

```text
JD 未提供, 已停止產出客製化文件.
請提供下列任一: JD 全文, 職缺 URL, 或 pkg/resume/jd/ 下的檔案路徑.
```

### Output

檔案放在 JD 旁, 與 JD 同 stem, 不加日期; 重做時就地覆蓋:

| 產出 | 原稿 | 成品 |
| --- | --- | --- |
| Cover letter | `jd/<company>/<stem>.coverletter.html` | `<stem>.coverletter.pdf` (1 頁) |
| 客製化履歷 | `jd/<company>/<stem>.resume.html` | `<stem>.resume.pdf` (2 頁) |

PDF 一律以腳本輸出 (在 repo 根目錄執行), 超過頁數上限時退出碼 `2`, 回去刪減內容, 不縮邊界或字級:

```bash
.agents/skills/job-analyze/scripts/print_pdf.sh pkg/resume/jd/<company>/<stem>.coverletter.html   # 上限 1 頁
.agents/skills/job-analyze/scripts/print_pdf.sh pkg/resume/jd/<company>/<stem>.resume.html        # 上限 2 頁
```

### 事實規則

- `事實來源`: [Resume.html](../../../pkg/resume/Resume.html) 為主; [pkg/projects/](../../../pkg/projects/) 專案頁可補細節, 但 Resume.html 沒有的經歷在回覆中標 `⚠️ 待確認: 不在 Resume.html`, 讓使用者決定是否補進主稿.
- `不宣稱缺口`: JD 的核心要求履歷沒有覆蓋時, 不把 JD 用詞寫進經歷, 不把`使用過`升級成`開發過`. 以`概念對應`講可轉移能力: `我的實作 -> 對應到 JD 的哪個概念`.
- `不混用機制`: 兩套獨立機制 (例: 設定驅動的 feature toggle 與依用戶狀態的 routing tag) 分開寫並點出差異, 不合併成一個看似更大的成果. 關係不明時標 `推論`.
- `不承諾未完成的事`: 尚未完成的作品, 自學計畫不寫進信或履歷.
- `不寫空泛收尾`: 不寫`期待把經驗帶到貴公司`一類願景段; 信可以在技能段後直接署名.
- `連結`: 給外部讀者的連結一律用 `https://bizshuk.github.io/...` 絕對網址; 本機相對路徑在 PDF 內失效. 信件標頭只放 email, 電話, LinkedIn, 不放作品集網址.

### Cover Letter

1. `草稿先在對話`: 預設先出中文草稿, 使用者確認後才寫英文 HTML. 草稿與定稿都走上方事實規則.
2. `結構`:

   | 段落 | 內容 |
   | --- | --- |
   | 開場 | 應徵職位與團隊; 引 JD 最關鍵的一句篩選條件, 一句定位 |
   | 證據清單 | 3-4 點, 每點 `JD 要求 -> 我的實作 (數字) -> 對應到 JD 的概念` |
   | 缺口 | 直接說明沒做過的核心要求 (`To be clear about the gaps`), 不附補救承諾 |
   | 其他技能 | 語言, 雲端, 證照, 與 JD 次要條件對齊 |
   | 署名 | `Regards,` + 姓名 |

3. `HTML`: 獨立列印頁 (pkg 規範中 cover letter 屬列印用豁免頁, 不套 `assets/css/`), 但仍需 `viewport`, `referrer` meta, `<style>` 首行 `/* pkg/resume/jd/<company>/<file>.html - print cover letter (A4, 1 page) */`, `:root { color-scheme: light; }`, `@page { size: A4; }`. 以庫內既有 `*.coverletter.html` 為版型參考. 未知的 job ID 或收件人寫 `Hiring Team`, 回覆中列為待補.

### 客製化履歷

1. `從主稿複製`: 以 Resume.html 為底建立 `<stem>.resume.html`, `不得`修改 Resume.html.
2. `調整`: 摘要改寫成對準 JD 的定位, 並主動交代缺口 (例: `Istio experience is at the deployment and usage level`); Skills 表把 JD 核心能力列在最前 (可新增如 `Traffic management` 的分類列); 經歷內子彈依 JD 相關度重排, 低相關舊職壓成一行; 刪除與 JD 無關的段落.
3. `樣式`: 沿用 `../../../../assets/css/article.css`, 另加 `@media print` 區塊 (A4, 去卡片背景, 縮字級與間距) 使 PDF 收在 2 頁.

### 回覆使用者

一行對位摘要 (哪幾條 JD 要求對到哪幾段經歷), 未覆蓋的核心要求, 不在 Resume.html 的事實清單, 以及 HTML 與 PDF 的絕對路徑和頁數.

## Archive Sweep

每次建檔或重評分後都對整個職缺庫跑一次, 規則由腳本決定, 不要手算日期:

```bash
python3 ~/projects/product/bizshuk.github.io/.agents/skills/job-analyze/scripts/archive_stale.py --dry-run
python3 ~/projects/product/bizshuk.github.io/.agents/skills/job-analyze/scripts/archive_stale.py
```

- `判準`: 符合以下任一條件即從 `jd/<company>/` 移到 `jd/archived/<company>/` (已在 git 追蹤的檔案用 `git mv`):
  1. `status` 為非成功終態 (`rejected`, `withdrawn`, `closed`), 立即封存 (不受 `3 個月` 限制)
  2. `created` (缺則 `fetched`) 早於今天往前推 `3 個月`, 且 `status` 非進行中 (`applied`, `screening`, `interviewing`, `offer`)
- `伴隨檔 (companion)`: 與 JD 同 stem 的 `<stem>.coverletter.*` 與 `<stem>.resume.*` 屬 `Customize` 產出, 不是 JD, 不計入檔數與排序總表; 腳本會隨 JD 一起移入封存目錄.
- `SKIP no-date`: 沒有 front matter 日期的檔案 (且非終態) 不動, 在回覆中列出請使用者處理.
- `進行中不封存`: `status` 為 `applied`, `screening`, `interviewing`, `offer` 的檔案由腳本跳過 (`SKIP active`), 因為進行中的流程仍需要它留在主表.
- `移動後同步`:
  - [jd/index.html](../../../pkg/resume/jd/index.html): 從 `排序總表` 與 `投遞追蹤` 移除該列, 加到 `已封存` 清單, 更新總檔數. 已封存的檔案之後`不得`再加回排序總表.
  - `相對連結`: `grep -rn '<檔名>' pkg/resume/jd/ pkg/resume/docs/` 找出其他檔案指向它的連結, 改成 `archived/<company>/` 下的新路徑.

## Common Mistakes

- `把分數當錄取機率`: 導致 Principal 這類高門檻職缺被壓到 30 分以下, 失去`還差什麼`的參照價值.
- `把匹配度當角色價值`: 高分只代表門檻低於能力, 也可能代表這是一個往下走的位子.
- `評估摘要寫成 JD 摘要`: 摘要區塊要寫`對照履歷的結論`, 不是複述職責.
- `漏掉投遞前必問`: 這一段是把評估轉成行動的介面, 沒有它整份檔案只能讀不能用.
- `機會全是雇主文案`: `impactful`, `fast-growing` 不是機會, 必須換成履歷上可舉證的東西.
- `路線圖只有投遞前`: 沒有 90 天與 1-3 年, 就無法回答`坐上去之後去哪`.
- `只更新 JD 檔忘了索引`: 排序總表, 檔數, 蒐集日期, 缺口分析清單四處要同步.
- `我的對位敘事寫成自誇`: 它的作用是`敘事順序`, 要明確指出先講哪句後講哪句, 以及哪個弱點必須主動處理而非迴避.
- `客製化文件寫成通用版`: 信與履歷必須指回 JD 的具體要求; 沒有 JD 時停止.
- `對話輸出整份分析`: 使用者要的是結論與檔案路徑, 不是在終端機滾動整頁.
