---
name: post
description: >
    Use when turning a page, note, or topic in this repo into social media
    posts for Instagram, Threads, RedNote (小紅書), or TikTok, or into a
    long-form Substack / Medium article, or when creating or updating a `.post.md` file. Triggers on: "/post", "post this",
    "social post", ".post.md", "轉成貼文", "寫成社群貼文", "發文文案",
    "IG 貼文", "Threads 文案", "小紅書文案", "TikTok caption", "Substack", "Medium", "長文", "long-form".
---

# Post

把一個主題改寫成各平台可直接複製的貼文, 存成與來源同名的 `.post.md`. 只產稿, 不發佈.

目標: $ARGUMENTS

## 輸出檔案 (Output File)

| 輸入                                  | 輸出                                            |
| ------------------------------------- | ----------------------------------------------- |
| `<dir>/XXX.html` 或 `<dir>/XXX.md`    | `<dir>/XXX.post.md`                             |
| 主題名稱, repo 內有對應頁面           | 該頁面旁的同名 `.post.md`                       |
| 主題名稱或純文字, repo 內沒有對應頁面 | `pkg/notes/concepts/<kebab-case-topic>.post.md` |

- 檔案由 frontmatter (有長文時必填, 見下節) 與 H2 平台區塊組成, 順序為 `## Instagram`, `## Threads`, `## RedNote`, `## TikTok`, `## Substack / Medium` (兩個平台共用同一份長文). 使用者指定平台時只寫指定的.
- H2 底下就是貼文本身: 圖片在前, 文案在後. 同平台有多則貼文時 (兩種語言, Threads 串文) 以單獨一行 `---` 分隔.
- `.post.md` 已存在時先讀取, 只更新要改的平台, 保留使用者手動修改的其他區塊.

```markdown
## Instagram

![<alt>](相對路徑)

<繁中 hook>

<正文>

#標籤 #標籤 #標籤

---

![<alt>](相對路徑)

<English hook>

<body>

#tag #tag #tag

## Threads

<繁中貼文>

---

<English post>

## RedNote

![<alt>](相對路徑)

<标题, 20 字以内>

<正文>

#话题 #话题 #话题 #话题 #话题

## TikTok

![<alt>](相對路徑)

<title, up to 90 characters>

<caption>

#tag #tag #tag

## Substack / Medium

![<alt>](相對路徑)

<繁中標題>

<繁中副標題, 一句話>

<開場, 不加標題>

### <小標>

<正文>

### 參考資料

- [<來源名稱>](https://...)

---

![<alt>](相對路徑)

<English title>

<English subtitle, one sentence>

<opening>

### <subhead>

<body>

### References

- [<source>](https://...)
```

## Frontmatter

供長文的 SEO 與標籤使用. 頂層就是預設語言 (繁中), `en:` 只放需要覆蓋的欄位, 沒寫的沿用頂層.

```yaml
---
title: <繁中標題, 與長文標題相同>
description: <繁中摘要, 約 80 字內>
slug: <kebab-case-english>
date: <YYYY-MM-DD>
tags: [<繁中標籤>, <3-5 個>]
image: <封面圖相對路徑>
en:
  title: <English title>
  description: <English summary, about 155 characters>
  tags: [<3-5 English tags>]
---
```

- `en` 必須覆蓋 `title`, `description`, `tags`. `slug`, `date`, `image` 預設共用, 英文版有專屬圖片時才在 `en` 覆蓋 `image`.
- `canonical_url` 只在文章已有自己的網址時填. 頂層填了, `en` 也要填英文版自己的網址, 不沿用頂層.
- 值含有 `: ` 或以特殊符號開頭時加引號.

## 平台規格 (Platform Spec)

`上限`是平台限制, 逐則計算; `寫法`是文案慣例. 使用者指定語言時以使用者為準.

| 平台              | 語言 (每種一則) | 文字上限                          | Hashtag                      | 圖片                  | 寫法                                               |
| ----------------- | --------------- | --------------------------------- | ---------------------------- | --------------------- | -------------------------------------------------- |
| Instagram         | 繁中, English   | 2200 字元                         | 3-5 (上限 5)                 | 必要, 1-10 張, 4:5    | 第一行是能獨立成立的 hook, 短段落, 結尾 CTA        |
| Threads           | 繁中, English   | 500 字元, emoji 以 UTF-8 bytes 計 | 0-1 (只認一個 topic tag)     | 選填, 最多 20 張      | 口語, 一則一個觀點, 結尾用開放式問題               |
| RedNote           | 簡中            | 標題 20 字, 正文 1000 字          | 5-8 (上限 10)                | 必要, 1-18 張, 3:4    | 第一行是帶 emoji 的標題, 條列重點, 朋友分享語氣    |
| TikTok            | English         | title 90, caption 4000 字元       | 3-5                          | 必要, 1-35 張, 9:16   | 第一行是引發好奇的 title, caption 2-4 句, 結尾 CTA |
| Substack / Medium | 繁中, English   | 不設上限, 見長文模式              | 3-5 (Medium 上限 5 個 topic) | 選填, 封面 1 張, 16:9 | 完整文章, 見長文模式                               |

查證狀態 (2026-12-29): Medium 的 5 個 topic 來自官方說明; Substack 的上限尚未查證. Threads 與 TikTok 張數來自官方文件; Instagram 10 張是 API 上限, hashtag 5 個來自 2025-12 的官方公告報導; RedNote 的數值沒有找到官方出處, 發文前以 App 顯示為準.

## 長文模式 (Long-form: Substack / Medium)

- 繁中與 English 各一篇完整文章, 以 `---` 分隔, 文章內部不用 `---`. 兩篇講同一個論點, 各自以該語言重新寫.
- 結構依序為: 標題, 副標題, 開場 (從讀者的處境或常見誤解切入), 3-7 個 `###` 小節, 帶走重點的結尾, 參考資料.
- 篇幅以說完論點為準, 參考值: 繁中 1200-2000 字, English 700-1200 words. 來源內容不足時就寫短.
- 以段落論述為主, 解釋原因與取捨; 步驟或對照才用清單. 不照搬來源的表格, Medium 沒有原生表格.
- 可用 `###`, `**`, 清單, 引言與連結. 連結一律用完整 `https://` URL, 只引用來源頁面列出的參考資料.
- 標籤只寫在 frontmatter 的 `tags`, 發佈時手動填入平台的 topic / tag 欄位, 內文不放 hashtag.

## 流程 (Workflow)

1. 讀完整份來源, 找出一個核心訊息, 2-4 個支持重點與目標讀者. 整頁塞不下時取最值得分享的一個角度.
2. 依平台規格逐則撰寫. 每種語言都從重點重新寫, 不逐句翻譯:
    - 繁中: 台灣用語 (影片, 質感, 攻略).
    - 簡中: 大陸平台用語 (视频, 干货, 测评), 不是繁轉簡.
    - English: 簡短, 口語, 主動語態.
3. 放圖片 (見下節).
4. 執行檢查, 修到 exit 0:

    ```bash
    python3 .agents/skills/post/scripts/check_post.py <path>/XXX.post.md
    ```

5. 回報檔案路徑, 以及仍缺圖的平台.

## 圖片 (Images)

- 依序取用: 來源頁面內的圖片, `assets/images/` 中主題相符的圖片. 路徑相對於 `.post.md`, 檔案必須存在於 repo.
- 每則 1-2 張, 通常不需要第 3 張. 第 1 張回答 "它幫你什麼, 它害你什麼", 兩秒內看懂; 內容需要補充時才加第 2 張放細節. 生圖後逐字檢查圖上的文字與數字.
- 找不到合適圖片時, 在圖片位置寫 `<!-- image: <比例>, <畫面描述> -->`, 並在回報中列出. 使用者要求生圖時才用 `img` skill, 存到 `assets/images/` 後換成 `![]()`.

## 文案規則 (Copy Rules)

- 事實, 數字與經歷只取自來源. 來源沒有第一人稱經驗時, 不寫 "我試了" 這類句子. 來源標為 `推論` 或附但書的內容保留其不確定性; 健康類主題保留就醫提醒.
- Instagram, Threads, RedNote, TikTok 不渲染 Markdown: 文案用純文字, 換行與 emoji, 不用 `**`, 行內連結, 表格或 H3.
- 中文貼文使用全形標點, 這是發佈內容, 不套用 repo 文件的半形慣例.
- 區塊內只有貼文: 不加 `繁體中文` / `English` 這類語言標籤, 也不加說明或字數註記.
