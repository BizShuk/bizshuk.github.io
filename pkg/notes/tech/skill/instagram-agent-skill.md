# instagram-agent-skill

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/Jakeschincariol/instagram-agent-skill |
| Type | `skill` |
| Author / License | Jake Schincariol (`opusjake.ai`) / `MIT` |
| Stats | 13,100 stars (`13.1k`), 2,000 forks (`2.0k`), 111 watching, 64 open issues, 27 open PRs, 2 commits (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 13 個管理 Instagram 帳號的 Claude Skills 與 5 支本機 Python 評分/去 AI 味腳本, 涵蓋 Reels 腳本, Hook 評分, 競品分析與文案檢查 |

## 摘要 (Summary)

`instagram-agent-skill` 提供 13 個斜線指令 (`/ig-reel`, `/ig-viral`, `/ig-caption`, `/ig-human` 等) 協助一人營運 Instagram 帳號, 並明確採「只生成不自動發文」的人工把關設計以避開 IG 封號風險. 最大優勢是內建 5 支無相依本機 Python 腳本 (含 26 種 Hook 公式評分, 165 wpm 節拍計時, 125 字元摺疊預覽與去 AI 味檢測), 且作者在 README 誠實公開 Hook 評分器的實測侷限 (`AUC 0.83` 抓爛開頭, 但挑爆款僅 `0.56`); 最大限制是內容與規則全為**英文語境**, 且 3 個月無新 commit. 適合`英文 IG 帳號營運者或借鑑其腳本化文案/Hook 檢核設計` (`觀望` / `局部參考`; 中文社群營運需自行改寫詞庫與截斷規則).

## 它是什麼 (What is it)

把 IG 內容產製與帳號健檢拆成 13 個斜線指令, 共用一份 `~/.claude/instagram/voice.md` 語氣設定檔, 並由 5 支本機 Python 工具做確定性檢查:

| 指令群組 | 包含指令 | 核心產出與對應腳本 |
| --- | --- | --- |
| 內容創作 | `/ig-reel`, `/ig-caption`, `/ig-carousel`, `/ig-story`, `/ig-repurpose` | 26 種 Hook 公式 (`hookscore.py`), 口播節拍表 (`beats.py`), 125 字元截斷預覽與 5 hashtag 上限檢查 (`caption.py`) |
| 競品與數據 | `/ig-viral`, `/ig-audit`, `/ig-profile` | 依帳號中位數倍數排名爆款 (`swipe.py`), 100 分個人檔案體檢 (`rubric.json`) |
| 規劃與互動 | `/ig-plan`, `/ig-comment`, `/ig-reply`, `/ig-dm` | 週更排程, 分層留言回覆與 DM 關鍵字私訊腳本 |
| 去 AI 味淨化 | `/ig-human` | 移除零寬字元與 154 個英文 slop 詞彙 (`humanize.py`), 5 維度擬人評分 (`detect.py`) |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 實測誠實度與去 AI 味機制 | 公開實測 AUC 數據, 本地清除零寬字元與 em dash/slop 詞 | Hook 評分無法預測爆款 (`AUC 0.56`), 僅能淘汰明顯爛開頭 | 誠實不浮誇, 適合當防呆下限 |
| 帳號安全與合規設計 | 零 API Key, 零自動發文/爬蟲, 避免違反 Meta 條款被封 | `/ig-viral` 需人工搭配瀏覽器提供素材, 自動化程度較低 | 安全設計正確 |
| 語言與平台時效性 | Python 腳本零外部套件相依, MIT 授權可自由改寫 | 詞庫 (`slop.json`) 與字數規則為英文設計; 平台規則易過時 | 中文/多平台用戶需自行在地化 |
| 維護活躍度 | `.claude-plugin` 完整且可一鍵安裝 | 全 repo 僅 2 commits (3 個月前), 累積 64 open issues 未消 | 屬靜態成品包, 需自行維護規則更新 |

### 實測誠實度與去 AI 味機制

- 證據: README `What I actually measured` (2026-12-12) 以 74 支真實短影音測試 `hookscore.py`, 抓出刻意寫爛的開頭達 `AUC 0.83`, 但區分同創作者的爆款與失誤僅 `AUC 0.56`; `/ig-human` 移除 18 種不可見字元與 154 個英文套話.
- 優勢: 罕見地在行銷 skill 中直接坦承「文字無法預測誰會爆紅, 只能淘汰開頭問候等低品質套話」.
- 劣勢: `未 clone 原始碼逐行檢視` Python 腳本與 `hooks.json` 正則細節; `detect.py` 屬啟發式規則而非真實偵測 API.
- 結論: 作為文案下限把關與移除 AI 排版指紋相當務實.

### 帳號安全與合規設計

- 證據: README `The fine print` (2026-12-12) 明訂所有 skill 只輸出可複製文字, 不代為發文或自動留言.
- 優勢: 完全不碰帳密與非官方瀏覽器自動操作, 保護主帳號不被 action-block.
- 劣勢: 使用者仍須手動貼文與整理競品資料餵給 `swipe.py`.
- 結論: 寧可多一步手動貼上也比被封號安全.

### 語言與平台時效性

- 證據: README 註明「The skills are in English」, 並舉例 IG 於 2025-12-18 將 hashtag 上限從 30 降為 5 才手動修正 linter.
- 優勢: 100% Python 標準庫 (`100%` Python), 改寫 `slop.json` 與截斷長度即可移植.
- 劣勢: 英文 `165 wpm` 語速與 125 字元截斷規則不直接適用繁/簡中文排版 (`推論`).
- 結論: 跨語言或跨平台 (如小紅書/Threads) 可參考本倉庫作者的 `humanizer` 思路或搭配 `post-st`.

## 細節 (Details)

- **Claude Code 安裝**:
  ```sh
  /plugin marketplace add Jakeschincariol/instagram-agent-skill
  /plugin install instagram-agent
  ```
- **初始化語氣檔**: 複製 `templates/voice.md` 至 `~/.claude/instagram/voice.md` 並附上 3 支自己的 Reels 讓 Claude 萃取語氣.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [marketingskills](marketingskills.md) — 涵蓋完整 SaaS / CRO / SEO / 付費廣告的行銷技能全集
- [humanizer](../anti-slop/writing/humanizer.md) — 專注於一般英文寫作去 AI 味的寫作 skill
- [GitHub Repository: Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
