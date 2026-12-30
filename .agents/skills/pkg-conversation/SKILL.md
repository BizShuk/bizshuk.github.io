---
name: conversation
description: >
    Use when creating, updating, or finding conversation topics, discussion
    questions, or text-podcast episodes under pkg/conversation/. Triggers on:
    "pkg/conversation", "conversation topic", "text podcast", "new episode",
    "對話主題", "討論問題", "聊天話題", "文字 Podcast", "新增一集".
---

# Conversation (`pkg/conversation/`)

> **共用規範**: 所有 `pkg/*/` 頁面的靜態 HTML, CSS tokens, 圖片政策, 索引同步與逐行雙語切換格式, 一律參照 [pkg/SKILL.md](../pkg/SKILL.md).

文字 Podcast (Small Text Podcast): 每集一個對話主題, 收錄討論問題與聊完後的筆記.

## 位置與概覽 (Where to Find)

- 根目錄: `/Users/shuk/projects/product/bizshuk.github.io/pkg/conversation/`
- 總覽頁: [pkg/conversation/index.html](../../../pkg/conversation/index.html)
- 結構範本: [001-small-text-podcast.html](../../../pkg/conversation/topics/001-small-text-podcast.html)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/conversation/
├── index.html              # 集數列表與關鍵字搜尋
└── topics/
    └── <NNN>-<slug>.html   # 單集頁面, 如 001-small-text-podcast.html
```

- **檔名**: `<NNN>` 為三位數流水號, 取現有最大值 + 1, 已發布的編號不重排; `<slug>` 為英文 kebab-case.
- **單集頁結構** (依序):
  - `<title>`: `EP.<NNN> <主題> — Conversation`; `<meta name="description">`: `EP.<NNN> — <主題>`.
  - `.topbar`: 返回 `../index.html` 的連結與日期 (`YYYY-MM-DD`).
  - `.ep-label` (`EP.<NNN>`), `<h1>` 主題 (寫成一個問句), `.lead` 一句話說明為什麼想聊.
  - `<h2>討論問題 (Questions)</h2>`: `<ol>`, 至少 3 題.
  - `<h2>筆記與想法 (Notes)</h2>`: `<ul>`, 聊完後持續補充.
  - 使用者提供的內容自帶段落 (如延伸方向, 對話小技巧) 時, 保留原段落與標題; 沒有筆記就省略 Notes, 不放空段落.
- **雙語內容**: 使用者提供中英對照時, 依 [002-travel-styles.html](../../../pkg/conversation/topics/002-travel-styles.html) 逐行成對包覆 `data-lang`, 預設 `lang-zh`, 引入 `lang-switch.css` 與 `lang-switch.js`; 中英分開編號的同一題合併為一題.
- **樣式**: 依序引入 `../../../assets/css/article.css` 與 `../../../assets/css/conversation-episode.css` (`.topbar`, `.ep-label`, `.lead`), 頁內不再寫 `<style>`. EP.001 的結構可沿用, 其 inline 樣式不複製.

## 內容規則 (Content Rules)

- 問題採開放式, 能引出經驗或取捨; 避免用是或否就能答完的問題.
- 筆記只寫使用者提供或有來源的內容; 對話尚未發生時只放背景與切入點, 不虛構對話, 引言或結論.
- 頁面公開: 對話對象的姓名, 聯絡方式與私事不寫入, 除非使用者明確要求. 面談紀錄不放這裡 (見 `AGENTS.md` 的 Interview notes).

## 建立與更新流程 (Create / Update)

1. 先搜尋 `topics/` 是否已有相同主題: 有則補充該集的問題或筆記, 沒有才開新集.
2. 依上方結構建立 `topics/<NNN>-<slug>.html`.
3. 在 `index.html` 的 `#episodes` 最上方加入卡片 (新到舊), 標題, 日期與說明和單集頁一致:

    ```html
    <article class="episode-card" data-search="ep<NNN> <英文與中文關鍵字>">
      <div class="episode-meta">
        <span>EP.<NNN></span>
        <span><YYYY-MM-DD></span>
        <span class="episode-tag"><Tag></span>
      </div>
      <h2 class="episode-title">
        <a href="topics/<NNN>-<slug>.html"><主題></a>
      </h2>
      <p class="episode-desc"><與單集頁 .lead 相同></p>
    </article>
    ```

4. 瀏覽器開啟 `index.html`, 確認新卡片可點入單集頁, 搜尋關鍵字可找到, 單集頁可返回列表.
