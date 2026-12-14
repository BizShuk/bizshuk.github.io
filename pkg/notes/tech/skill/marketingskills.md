# marketingskills

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/coreyhaines31/marketingskills> |
| Type | `skill` |
| Author / License | Corey Haines (`coreyhaines31`) / `MIT` |
| Stats | 65,900 stars (`65.9k`), 9,800 forks (`9.8k`), 411 watching, 17 open issues, 7 open PRs, 1,869 commits, `v2.14.59` (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 專為技術行銷與創業者設計的 AI Agent 行銷技能大全, 涵蓋 50+ 個 CRO, 文案, SEO, AI 搜尋優化 (AEO), 定價與成長工程 Skill |

## 摘要 (Summary)

`coreyhaines31/marketingskills` 是目前社群最完整且維護極度活躍的「全端行銷」Agent Skills 套件庫 (`65.9k` stars, `1,869` commits), 涵蓋超過 50 個互相交叉參照的技能 (`cro`, `copywriting`, `seo-audit`, `ai-seo`, `programmatic-seo`, `pricing`, `onboarding`, `cold-email`, `ab-testing` 等). 最大優勢是以共享上下文檔案 `.agents/product-marketing.md` 作為單一真實來源, 確保所有技能產出一致的產品定位與受眾語氣; 最大限制是高度聚焦於 SaaS / 軟體產品的英文成長行銷, 且包含「Verified Partners」商業 MCP 整合導引 (雖標榜不影響核心推薦). 適合`獨立開發者, SaaS 創辦人與 Growth Engineering 團隊` (`建議採用`).

## 它是什麼 (What is it)

將軟體行銷與成長工程拆解為七大互連領域, 所有技能都會優先讀取 `product-marketing` 上下文文件:

| 領域 | 代表 Skills | 核心任務 |
| --- | --- | --- |
| SEO & Content | `seo-audit`, `ai-seo` (GEO/AEO), `programmatic-seo`, `schema`, `site-architecture`, `content-strategy` | 技術 SEO 健檢, AI 搜尋引用優化, 程式化 SEO 規模頁面與 JSON-LD |
| CRO & 轉換流程 | `cro`, `signup`, `onboarding`, `popups`, `paywalls` | 註冊流程減阻, 頁面轉換優化與付費牆時機設計 |
| 文案與外發 | `copywriting`, `copy-editing`, `cold-email`, `emails`, `social`, `sms` | 著陸頁文案重寫, B2B 冷開發信與自動化郵件序列 |
| 廣告與歸因 | `ads`, `ad-creative`, `ab-testing`, `analytics`, `attribution`, `conversion-tracking` | Google/Meta/LinkedIn 廣告素材, A/B 測試判讀與轉換追蹤 |
| 成長與留存 | `referrals`, `free-tools`, `churn-prevention`, `community-marketing` | 免費工具引流, 推薦機制與流失挽回 |
| 策略與 GTM | `pricing`, `launch`, `competitors`, `competitor-profiling`, `marketing-ideas`, `marketing-psychology`, `marketing-council` | 定價分級, 競品比較頁 (`X vs Y`), 行銷心理學與專家視角審議 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 上下文一致性與技能連動 | 強制先讀 `.agents/product-marketing.md`, 技能間具明確依賴圖 | 一次裝全套 (50+ skills) 可能增加 agent 觸發選取負擔 | 建議搭配 `product-marketing` 並按需選裝 |
| 跨 Agent 與打包格式 | 支援 `npx skills`, Claude/Codex plugins, SkillKit, Claude Web ZIP 與 Perplexity ZIP | Claude Code 在非互動環境執行 `npx skills` 需顯式加 `-a claude-code` | 多平台發行做到了極致 |
| 商業合作與中立性 | 核心為純 MIT Markdown 工作流; `PARTNERS.md` 公開揭露合作規則 | README 列出 7 家付費/商業生態系夥伴 (Converly, Ploy, Omnia 等) | 核心無綁定, 外部 MCP 依需求選用 |
| 維護品質與測試 | 含 `evals/`, `tests/`, `validate-skills-official.sh`, 幾乎每日更新 (`v2.14.59`) | `未 clone 原始碼逐行檢視` 個別 `SKILL.md` 的觸發重疊率; v1->v2 曾更名 17 個 skill | 目前品質最高的行銷 skill repo |

### 上下文一致性與技能連動

- 證據: GitHub README `How Skills Work Together` (2026-12-12) 顯示所有 7 個群組皆以 `product-marketing` 為根節點, 且支援跨技能交叉引用 (`copywriting <-> cro <-> ab-testing`).
- 優勢: 避免 AI 寫冷開發信時講一套定位, 寫 Landing Page 又講另一套.
- 劣勢: `未 clone 原始碼逐行檢視` 所有 50+ 份 `SKILL.md` 的字數與 token 負擔; 從 v1.x 升級 v2.0 需手動清理舊名稱資料夾 (`page-cro` 等 17 個).
- 結論: `結構化行銷知識庫的標竿設計`.

### 跨 Agent 與打包格式

- 證據: README `Installation` (2026-12-12) 提供 9 種安裝法, 包含針對 Claude.ai Web 精簡 description 的 `*-claude-web.zip` 與針對 Perplexity 的 `*-perplexity.zip`.
- 優勢: 不論在 CLI, IDE 還是網頁端都能直接使用.
- 劣勢: Web ZIP 版不會自動設定本機 CLI 或 MCP server.
- 結論: 可攜性極佳.

## 細節 (Details)

- **建議安裝 (Claude Code)**:

  ```sh
  # 全套或指定技能
  npx skills add coreyhaines31/marketingskills -a claude-code
  npx skills add coreyhaines31/marketingskills --skill cro copywriting -a claude-code
  ```

- **或透過 Claude Code Plugin**:

  ```sh
  /plugin marketplace add coreyhaines31/marketingskills
  /plugin install marketing-skills
  ```

- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [claude-seo](seo/claude-seo.md) — 專精於全站技術 SEO / GEO / AEO 稽核與多格式報告的深度技能包
- [seo-skills](seo/seo-skills.md) — 跨 10 宿主, 零依賴 Python stdlib 運算, 18 語系市場門戶與 CI 門禁的 SEO / GEO 工作台
- [instagram-agent-skill](instagram-agent-skill.md) — 專注於 Instagram 帳號營運與短影音腳本的技能包
- [GitHub Repository: coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
