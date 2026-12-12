# bizshuk.github.io — 術語表 (Terminology)

## 個人作品集 (Personal Portfolio)

| 術語 (Term) | 英文 (English) | 定義 (Definition) | 出處 (Source) |
| --- | --- | --- | --- |
| 作品集入口 | Gallery Landing | 根路徑首頁, 展示各子頁面卡片與外部連結列 | `index.html` |
| 作品集卡片 | Gallery Item | 單一正方形圖片區塊, 由 `link`, `img_title`, `style.backgroundImage` 組成 | `data/gallery.json` |
| 裝飾卡片 | Decorative Tile | `link` 為空字串的作品集卡片, 僅展示圖片不具導覽功能 | `index.html`, `data/gallery.json` |
| 外部連結列 | External Links Bar | 位於 gallery 上方靠右對齊的個人外部社群與平台連結 | `index.html` |

## 履歷展示 (Resume Showcase)

| 術語 (Term) | 英文 (English) | 定義 (Definition) | 出處 (Source) |
| --- | --- | --- | --- |
| 履歷主稿 | Resume Source | 以 Markdown 維護的履歷正本, 與展示頁及匯出 PDF 對應 | `pkg/resume/Resume.md` |
| 職缺庫 | JD Library | 存放已評估職缺分析與匹配度評分的 Markdown 目錄 | `pkg/resume/jd/` |
| 就業結果資料集 | Employment Outcomes Dataset | 跨市場畢業生就業結果的結構化資料目錄 | `pkg/resume/data/` |

## 衝浪與生活 (Surf & Lifestyle)

| 術語 (Term) | 英文 (English) | 定義 (Definition) | 出處 (Source) |
| --- | --- | --- | --- |
| 衝浪雜誌頁 | Surf Editorial | 以 Uluwatu 衝浪照片為核心的個人衝浪紀錄與浪點介紹頁 | `pkg/surf/index.html` |
| 保養紀錄 | Skincare Log | 保養, 彩妝, 醫美療程與成分的單檔 HTML 紀錄集合 | `pkg/skincare/index.html` |

## 技術內容與筆記 (Engineering & Notes)

| 術語 (Term) | 英文 (English) | 定義 (Definition) | 出處 (Source) |
| --- | --- | --- | --- |
| 職涯路線圖 | Career Roadmap | 各技術與領域的學習路線圖與實戰指南 | `pkg/career-roadmap/index.html` |
| 演算法題庫 | Coding Archive | 演算法題解與共用 Go 資料結構套件 | `pkg/coding/index.html` |
| 實驗沙盒 | Go Playground | Go 演算法與資料結構獨立實驗集 | `pkg/playground/index.html` |
| 系統架構圖 | Architecture Viewer | 互動式系統架構圖檢視頁集合 | `pkg/architecture/index.html` |
| 經典文章 | Classic Articles | 封存與整理的長文閱讀頁面集合 | `pkg/articles/index.html` |
| 個人筆記 | Personal Notes | 技術評估, 閱讀摘要與清單索引 | `pkg/notes/index.html` |

## App Store 政策頁 (App Store Policy Pages)

| 術語 (Term) | 英文 (English) | 定義 (Definition) | 出處 (Source) |
| --- | --- | --- | --- |
| 政策頁目錄 | Policy Directory | 集中託管各 Apple 平台 app 的介紹, 隱私權政策與版權頁 | `pkg/copyright/index.html` |
| 商店同步腳本 | Store Release Script | 將上游 `appstore/` 產物同步至對應子目錄的腳本 | `scripts/release-store.sh` |

## 根網域入口 (Shuks Root Domain)

| 術語 (Term) | 英文 (English) | 定義 (Definition) | 出處 (Source) |
| --- | --- | --- | --- |
| 根網域頁面 | Shuks Landing | `shuks.dev` 根網域的靜態首頁, 隱私權政策, `ads.txt` 與 `robots.txt` | `pkg/shuks/index.html` |

## 狀態值 (Status Values)

| 狀態 | 字面值 (Literal) | 語意 | 出處 |
| --- | --- | --- | --- |
| 有連結卡片 | `link` 非空字串 | 渲染為 `<a>`, 點擊於新分頁開啟對應子頁面 | `index.html`, `data/gallery.json` |
| 裝飾卡片 | `link` 為 `""` | 渲染為 `<div>`, 僅顯示圖片無導覽 | `index.html`, `data/gallery.json` |

## 縮寫 (Abbreviations)

| 縮寫 | 全稱 | 說明 |
| --- | --- | --- |
| JD | Job Description | 職缺說明與分析檔案 |
| CV | Curriculum Vitae | 個人履歷 |
