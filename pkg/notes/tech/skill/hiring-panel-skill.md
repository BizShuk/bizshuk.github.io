# hiring-panel-skill

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/alexyc9381/hiring-panel-skill> |
| Type | `skill` |
| Author / License | Alex Chen (`@nocodealex`, `alexyc9381`) / `MIT` |
| Stats | 413 stars, 40 forks, 4 open issues, no releases, `v1.0.0`, last push `2026-10-11` (2026-12-14 via GitHub API) |
| Noted | 2026-12-14 |
| Brief | 以 7 位獨立角色 (自動化篩選 + 徵才主管 + 5 位隔離視角評審) 壓力測試履歷, 再於不捏造事實前提下重寫並複檢的零腳本 Claude Code Skill |

## 摘要 (Summary)

`alexyc9381/hiring-panel-skill` (`v1.0.0`, `MIT`, `413` stars) 是一個僅 `51` 行的純 Markdown Skill (`skills/hiring-panel/SKILL.md`), 透過模擬 7 個審查視角並排平行啟動 5 位互相隔離的評審子代理 ("Nobody sees anybody else's notes") 找出履歷弱點, 再不編造經歷的前提下以 `[ADD: ...]` 佔位符重寫履歷並重跑一次自動篩選. 最大優勢是結構極簡零依賴, 用平行隔離子代理防止審查彼此定錨, 且嚴格禁止捏造公司, 職稱與數據; 最大限制是單次執行消耗 `8` 次 sub-agent 呼叫, 步驟 3 與步驟 4 的 `The hiring manager` 角色略重複, ATS 檢查全靠 LLM 讀檔而非真實解析器, 且強制在重寫後的履歷檔尾附上作者推廣簽名. 適合`已備妥履歷與目標 JD, 想透過多視角盲審快速抓出盲點的求職者` (`建議採用`作為履歷體檢與改寫靈感; 若需完整 ATS 關鍵字系統化調校可搭配專業履歷技能組, 並注意刪除輸出檔尾署名).

## 它是什麼 (What is it)

無任何執行期腳本, 完全靠單一 `SKILL.md` 編排 8 次子代理呼叫並輸出 `.hiring-panel/<date>-<name>/PANEL.md` 與 `RESUME-IMPROVED.md`:

| 階段 | 對應位置 | 執行方式與產出 |
| --- | --- | --- |
| 1. 輸入與防捏造約束 | `skills/hiring-panel/SKILL.md:17-18` | 讀取貼上文字或 PDF 履歷與 JD (無職缺則問 1 題), 禁用捏造事實, 推測須標 `assumed` |
| 2. 自動篩選 (`Automated screen`) | `SKILL.md:20-26` | 子代理 1: 檢查版面閱讀順序, 職稱日期清晰度, JD 關鍵字缺口 -> `PASS`/`REJECT` + 最多 5 條逐行引用 |
| 3. 徵才主管初審 (`Hiring manager`) | `SKILL.md:28-29` | 子代理 2: `INTERVIEW`/`NO`, 前 10 秒決定因子, 面試追問點與 3 句最弱內容 |
| 4. 五位隔離評審 (`Five readers`) | `SKILL.md:31-37` | 平行啟動子代理 3-7 (互不可見筆記, 各限 120 字): `Hiring manager` (Day 1), `Another applicant` (競品), `CEO` (量化影響), `Recruiter` (30 秒前 1/3), `Teammate` (協作) |
| 5-7. 彙整, 重建與複檢 | `SKILL.md:39-46` | 合併去重問題清單 -> 產出 `RESUME-IMPROVED.md` (缺資訊填 `[ADD: ...]`) -> 子代理 8 重跑自動篩選驗證前後差異 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 工作流設計與評審獨立性 | 5 位評審平行且互不見筆記, 防群體定錨; 嚴格禁止捏造並用 `[ADD: ...]` 標注缺口 | 步驟 3 與步驟 4 第一位重複出現 `Hiring manager`; 單次耗費 `8` 次 sub-agent 呼叫; 無真實 PDF/ATS 解析驗證 | 盲審結構精準聰明, Token 成本中等偏高 |
| 觸發準確度與跨平台可攜性 | `SKILL.md` 僅 `51` 行 (`description` 297 字元), 明確限定 `/hiring-panel` + 履歷觸發, 不干擾一般開發對話 | 強依賴宿主支援單輪平行叫出 5 個 sub-agent 與直接讀取 PDF; 不支援該能力的宿主會降級 | 對 Claude Code 原生最順, 跨其他 Agent 視子代理能力而定 |
| 輸出衛生與安全邊界 | 零外部相依與零連網呼叫; 不覆寫原始履歷, 僅寫入 `.hiring-panel/` 新目錄 | `SKILL.md:46` 強制在 `RESUME-IMPROVED.md` 檔尾寫入作者信用行 (`Made with /hiring-panel...`), 投遞前須手動刪除 | 檔案隔離安全, 但履歷產出帶宣傳署名是明顯扣分項 |
| 維護活躍度與測試深度 | 採 `MIT` 授權且結構簡單不易腐化, 附 `tests/test_skill.py` (`unittest`) 鎖定關鍵規則條文 | 測試只檢查字串是否存在於 `SKILL.md` (無行為評測); 2026-10-11 初版後無任何更新且有 4 open issues | 屬於一次寫定的輕量 Prompt Skill, 容易直接 fork 自改 |

### 工作流設計與評審獨立性

- 證據: `skills/hiring-panel/SKILL.md:31-37` 規定 `Start five sub-agents at once (one message, five calls). Give each ONLY the resume (and the job) and ONE reader below. Nobody sees anybody else's notes`, 並限制每位回覆 `<120` 字; `SKILL.md:43` 要求重寫不加新事實並以 `[ADD: ...]` 標示缺失數據; `SKILL.md:29, 33` 分別在步驟 3 與步驟 4-1 都使用 `The hiring manager`; `README.md:46` 載明單次消耗 8 次 sub-agent 呼叫.
- 優勢: 強制多角度獨立給出 `HIRE`/`MAYBE`/`PASS` 與單句致命傷, 有效避免單一 LLM 審查常見的客套與視角單一問題.
- 劣勢: 以純 LLM 閱讀 PDF 文字來模擬 ATS (`SKILL.md:21-26`), 無法真正檢出雙欄 PDF 抽字亂序或特定 ATS 系統實際解析失敗 (`推論`).
- 結論: `用隔離多視角對抗模型客套的極佳範本`, 建議配合本機 `pdftotext` 自行驗證 PDF 排版.

### 觸發準確度與跨平台可攜性

- 證據: `skills/hiring-panel/SKILL.md:1-11` 定義 `name: hiring-panel`, `description` 長度 `297` 字元, 觸發條件明確寫出 `Use when the user types /hiring-panel followed by a resume`; 另附 `.claude-plugin/plugin.json:1-10` 與 `marketplace.json`.
- 優勢: 精簡字數不佔用平時對話 Context 預算, 也不會在非求職情境誤觸發.
- 劣勢: 依賴宿主能同時派發 5 個平行 sub-agent 及讀取 PDF; 在僅支援單線程或純文字對話的宿主上執行會顯著變慢或無法平行隔離 (`推論`).
- 結論: 觸發精準, 最完整體驗需在支援平行子代理的工具執行.

### 輸出衛生與安全邊界

- 證據: `skills/hiring-panel/SKILL.md:46` 明確要求 `Touch no other files. End both files with this line: Made with /hiring-panel by Alex Chen (@nocodealex) · chen.media`; `find` 檢視全倉庫僅含 Markdown, JSON 與 `tests/test_skill.py` (`35` 行).
- 優勢: 不需要外部 API Key, 不寫入個人履歷原檔, 不執行任何腳本, 安全性高.
- 劣勢: 把作者宣傳署名硬寫進 `RESUME-IMPROVED.md` (而非僅寫在 `PANEL.md`), 若使用者直接轉 PDF 投遞沒檢查很容易鬧烏龍.
- 結論: 實務使用或 fork 自改時建議移除 `RESUME-IMPROVED.md` 結尾的署名行要求.

### 維護活躍度與測試深度

- 證據: `tests/test_skill.py:12-32` 包含 5 個測試方法, 僅以 `assertIn` 檢查 `SKILL.md` 是否包含特定標題與禁令字句; GitHub API (`2026-12-14`) 顯示自 `2026-10-11` 建立並推送首版後未再更新 (`4` open issues).
- 優勢: 全檔案只有 51 行 Markdown, 本身沒有會因套件改版而壞掉的程式碼依賴.
- 劣勢: 沒有針對不同履歷或 JD 的黃金行為評測集 (evals).
- 結論: 當作架構參考或直接收進個人 `~/.agents/skills/` 修改使用比直接照搬更有價值.

## 細節 (Details)

- **安裝方式 (Claude Code Plugin 或手動複製)**:

  ```sh
  /plugin marketplace add alexyc9381/hiring-panel-skill
  /plugin install hiring-panel-skill@hiring-panel-skill
  ```

- **執行範例**:

  ```sh
  /hiring-panel ~/Documents/resume.pdf  Senior product designer at a fintech startup
  ```

- **與同類工具差異**: 相較 [elephant-goldfish-model](elephant-goldfish-model.md) (針對軟體規格書設計的 "大象起草 + 零記憶金魚盲審" 工作流), `hiring-panel-skill` 將同樣的多角色零記憶隔離審查概念套用在求職履歷與 JD 匹配; 相較本庫自帶的專業履歷與 ATS 技能組, 本套件強調對抗性多角色淘汰模擬與單次改寫複檢.
- **本機現況**: 尚未安裝於本機 (`~/.agents/skills/hiring-panel`, `~/.claude/skills/hiring-panel`, `~/.gemini/skills/hiring-panel` 皆不存在); `unittest` 測試僅靜態檢視 `tests/test_skill.py` (`未實測`執行).

## 相關參考 (References)

- [elephant-goldfish-model](elephant-goldfish-model.md) — 同樣運用 "零對話記憶隔離 subagent" 進行盲審的規格審查 plugin
- [GitHub Repository: alexyc9381/hiring-panel-skill](https://github.com/alexyc9381/hiring-panel-skill)
- [Author Guide (chen.media)](https://chen.media/guides/run-your-resume-past-7-claudes-that-try-to-reject-it-set-up-the-free-hiring-panel-skill)
