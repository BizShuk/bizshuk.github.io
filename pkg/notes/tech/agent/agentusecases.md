# Agent Use Cases (`agentusecases.ai`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://agentusecases.ai> |
| Type | `link` / `service` |
| Author / License | Alex Finn (`a@alexfinn.ai`) / 閉源網站服務 (內容為公開網路案例彙編) |
| Stats | `2,584` use cases, `27` agents, `11` topics, `40` intent pages, last updated `2026-12-07` (`2026-12-14` via HTTP fetch & `/llms.txt`) |
| Noted | 2026-12-14 |
| Brief | 每日彙整公開社群真實 AI Agent 實作案例的策展目錄站, 依 Agent 工具, 工作主題與具體意圖分類, 並附上可複製 Prompt 模板與失敗踩坑提醒 |

## 摘要 (Summary)

`agentusecases.ai` 是由 Alex Finn 營運的 AI Agent 真實應用案例目錄網站 (`2,584` 筆案例, 涵蓋 `Claude Code`, `OpenClaw`, `Codex`, `n8n`, `ChatGPT Agent` 等 `27` 款工具). 最大優勢是分類維度務實——除傳統主題分類外, 另建 `40` 個任務導向 `/intents` 頁, 每筆案例都附原貼文連結, 實際踩坑註記 (`Worth knowing`) 與可直接套用的 `[placeholder]` Prompt 模板, 且提供無廣告追蹤的 `/feed.xml` 與 `/llms.txt`; 最大限制是網站宣稱每日掃描更新, 但實測最後更新停在 `2026-12-07` (`7` 天前), 且"最新"批次混入 `2025` 年舊討論串, 案例多為策展改寫而非可直接複製的完整設定檔. 適合`尋找 Agent 落地靈感, 觀察不同 Agent 實務強弱分佈與訂閱 RSS 趨勢追蹤` (`建議採用`作為靈感與選型參考; 不適合當作一鍵部署腳本庫).

## 它是什麼 (What is it)

從 X, Reddit, Hacker News, 個人部落格 (`stephanmiller.com`, `dev.to`) 與外部媒體 (`tmtpost.com`) 等公開來源收集"人類實際讓 AI Agent 完成什麼任務"的結構化目錄, 並經人工審核改寫後發布:

| 頁面 / 入口 | 規模 / 內容 | 主要用途 |
| --- | --- | --- |
| 主目錄與搜尋 (`/`, `⌘K`) | `2,584` 筆案例, 支援 `top` / `new`, 搜尋與本機 `localStorage` 收藏清單 | 快速瀏覽熱門與新進案例, 寄送個人收藏清單至信箱 |
| Agent 分頁 (`/agents`) | `27` 款 Agent (`Claude Code` 378, `Claude` 280, `Grok Bot` 155, `OpenClaw` 144, `Codex` 127, `n8n` 116 等) | 橫向比較某款 Agent 最常被用來處理哪些類型任務 |
| 主題與意圖 (`/topics`, `/intents`) | `11` 大主題 (`Software & DevOps` 497 最多) + `40` 個具體工作頁 (門檻 `>= 5` 筆才成頁) | 用明確目標反查適配 Agent (例如追帳款, 整理收件匣, 報稅, PR 審查) |
| 單頁案例 (`/use-case/<slug>`) | 拆成 `What they did`, `How it went`, `Worth knowing`, `Try it yourself` Prompt 與 `Read the original` | 快速掌握做法, 結果與限制, 一鍵複製含佔位符的通用 Prompt |
| 訂閱與機器入口 (`/feed.xml`, `/llms.txt`) | RSS 2.0 (最新 `60` 筆) + `llms.txt` (`7,208` bytes) + `Daily 5` 電子報 | 免註冊追更最新案例, 或供 AI Agent 直接索引站內主題與 `/intents` 結構 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 收錄規模與導覽設計 | 結合 Agent, 主題, 具體 `/intents` 與 `Copy prompt` 模板, 搜尋導向清晰 | 案例為策展摘要而非完整程式碼或 workflow JSON; `27` 代理含冷門條目 | 找題目與評估工具邊界效率高, 落地仍需點回原文 |
| 策展品質, 時效與溯源 | 每則附 `Read the original` 來源與 `Worth knowing` 踩坑提醒, 投稿採人工審核 | 宣稱每日更新但停在 `2026-12-07`; "New" 混入 `Jul/Aug 2025` 舊貼文 | 證據溯源佳, 但不能把"新收錄"當成最新技術動態 |
| 商業模式與隱私邊界 | 無廣告追蹤器, 不賣信箱且不綁 IP; 收藏清單存瀏覽器 `localStorage`; 贊助規則透明 | 全站反覆出現作者自有課程與週報導流; `/sponsor` 結帳會暫存未完成信箱 | 隱私對一般訪客與 RSS 訂閱者十分友善 |
| 機器可讀性與自動化 | 原生提供 `/llms.txt`, `/feed.xml` (60 筆), `/sitemap.xml` 與 `WebSite` JSON-LD | `/api/` 禁止爬蟲且無公開 API 匯出; RSS 摘要未附 `Try it yourself` Prompt | 對閱讀器與 LLM 檢索友善, 不便於外部程式批次拉庫 |

### 收錄規模與導覽設計

- 證據: `2026-12-14` 實測抓取 `/` 與 `/agents` 與 `/topics` 與 `/intents` HTML: 全站收錄 `2,584` 筆案例, `27` 款 Agent (`Claude Code` `378`, `Claude` `280`, `Grok Bot` `155`, `OpenClaw` `144`, `Codex` `127`, `n8n` `116`, `ChatGPT` `113`, `ChatGPT Agent` `102`), `11` 個主題 (`Software & DevOps` `497`, `Work & Operations` `479`, `Life Admin & Home` `347`) 與 `40` 個至少含 `5` 筆案例的 `/intents` 頁面; 單頁 `/use-case/generate-weekly-obsidian-vault-reports-from-clips-and-git-di` 展示可複製 Prompt 區塊.
- 優勢: 按"要完成什麼具體工作"(`/intents`, 如 `Which AI agents chase invoices?`) 找解法的路徑比一般工具名錄直覺得多.
- 劣勢: 單頁只給簡短改寫版做法與通用 `[placeholder]` Prompt, 缺少像 GitHub repo 那樣的具體設定檔, 環境依賴或錯誤日誌; 部分歸類於 `Custom agent` 或 `Meta Muse` 等項目的泛化性有限 (`推論`).
- 結論: 適合作為"這件事大家怎麼用 Agent 解"的實務目錄, 但實作仍須參照原連結.

### 策展品質, 時效與溯源

- 證據: `/about` (`2026-12-14` 抓取) 明載 Alex Finn 人工審核投稿並在後續更新核對來源; 抽樣檢查 `/use-case/generate-weekly-obsidian-vault-reports-from-clips-and-git-di` 明確指出 OpenClaw 內建腳本排程靜默失敗與 LLM 偽造輸出的風險 (`Worth knowing`). 但首頁標示 `Updated Dec 7, 2026`, `/feed.xml` `lastBuildDate` 與 `/sitemap.xml` `lastmod` 皆停在 `2026-12-07` (`2026-12-14` 距今已 `7` 天), 且 `Mon, Dec 7` 的 `7` 筆 `New` 案例中有 `2` 筆 Reddit 案例標註為 `Jul 2025` 與 `Aug 2025`.
- 優勢: 不只報喜不報憂, 例如在 Obsidian 自動化與 ChatGPT Agent 實測案例中都有點出月限額耗盡或排程靜默失敗等真實限制.
- 劣勢: 首頁副標 `scanned from across the web every day` 與實際更新週期存在落差, 且"New"僅代表"新入庫時間"而非原始貼文發生時間.
- 結論: `策展把關與失敗紀錄有誠意`, 但檢視案例時需同時核對原貼文年份與模型版本是否過時.

### 商業模式與隱私邊界

- 證據: `/sponsor` 與 `/privacy` (`2026-12-14` 抓取): 變現來源為 `$500/week` 週期贊助位 (抓取時顯示 `3 sold`, 露出於 `Daily 5` 信件與頁尾 sponsor bar, 帶 `utm_source=agentusecases`), 以及導流至創辦人 Alex Finn 的 `Vibe Coding Academy` 與 `Ship/It Weekly`; `/privacy` 承諾無廣告追蹤器, 不販售/共享訂閱者信箱, 僅依主機國家標頭設定發信時區而不保存 IP, 瀏覽器收藏清單只存於本機 `localStorage` (`auc-theme`, `auc-sponsor-hidden`).
- 優勢: 純瀏覽與透過 RSS 訂閱幾乎不留個資, 商業導流與贊助版位揭露清楚, 沒有侵入式彈窗或第三方廣告追蹤碼.
- 劣勢: 每個頁面皆固定安插創辦人課程卡片與輪播式 sponsor bar; 若在 `/sponsor` 輸入信箱進入 Stripe Checkout 但未完成付款, 系統會暫存信箱與 Checkout ID (雖聲明不會發追蹤信).
- 結論: `隱私邊界清楚且變現方式乾淨`.

### 機器可讀性與自動化

- 證據: `2026-12-14` 實測 `HTTP 200`: `/llms.txt` (`7,208` bytes) 完整列出 `11` 個主題與 `40` 個 `/intents` 連結及筆數; `/feed.xml` (`35,160` bytes) 提供 `60` 筆 RSS 2.0 條目; `/robots.txt` 開放 `/` 並將 `/api/`, `/stats/`, `/review/` 設為 `Disallow`; 站體運行於 Vercel Next.js SSG/ISR (`x-nextjs-prerender: 1`).
- 優勢: 同時兼顧人類閱讀 (`⌘K`), 傳統訂閱 (`/feed.xml`) 與 AI Agent 檢索 (`/llms.txt` + 靜態預渲染 HTML), 不需 API key 就能把新案例接入既有 RSS 閱讀器.
- 劣勢: 沒有開放公開 JSON API (`Disallow: /api/`), 且 `/feed.xml` 只包含簡短摘要與 `/use-case/...` 連結, 若要取用 Prompt 內容仍需再抓單頁 HTML.
- 結論: `對個人 RSS 追蹤與 LLM 直接瀏覽相當友善`, 但不支援批次資料集匯出.

## 細節 (Details)

- **RSS 訂閱位置**: `https://agentusecases.ai/feed.xml` (最新 `60` 筆新收錄案例).
- **LLM 索引入口**: `https://agentusecases.ai/llms.txt` (`7,208` bytes, 含全部 `Topics` 與 `Specific jobs` 清單).
- **本機狀態**: 線上靜態/ISR 網站服務, 無本機安裝項目; 收藏清單僅存在使用者瀏覽器 `localStorage`.
- **注意事項**: 瀏覽案例時需留意卡片標記的原始來源日期 (部分新上架案例來自 `2025` 年舊貼文), 實際套用前建議點進 `Read the original` 確認工具與價格現況.

## 相關參考 (References)

- [Agent Use Cases 首頁](https://agentusecases.ai)
- [About / 策展審核說明](https://agentusecases.ai/about)
- [Privacy Policy](https://agentusecases.ai/privacy)
- [RSS Feed (`feed.xml`)](https://agentusecases.ai/feed.xml)
- [LLM Index (`llms.txt`)](https://agentusecases.ai/llms.txt)
