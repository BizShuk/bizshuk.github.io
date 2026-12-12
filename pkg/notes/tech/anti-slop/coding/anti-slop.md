# anti-slop (`dmmulroy/anti-slop`)

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/dmmulroy/anti-slop> · <https://skills.sh/dmmulroy/anti-slop> |
| Type | `tool` (Oxlint JS plugin, 需 vendor 進 repo) + `skill` (`install-anti-slop`, 負責安裝與更新) |
| Author / License | Dillon Mulroy / MIT |
| Stats | 6,590 stars, 185 forks, 36 open issues + PR, 38 commits, last push 2026-11-20, 無 release, `package.json` 為 `private: true`, `version 0.1.2` (2026-12-03 via GitHub API) |
| Noted | 2026-12-03 |
| Brief | 一組主觀的 Oxlint 規則, 擋下 TypeScript / JavaScript 中"缺乏型別證據"的寫法 (`unknown` 參數, 連鎖 type assertion, `Reflect.get`, module mocking 等), 讓 agent 寫的程式碼留下可驗證的型別證據 |

## 摘要 (Summary)

- 這是本 category 中唯一處理`程式碼 slop`的條目: 18 條 generic rule + 5 條選用的 Effect rule, 以 Oxlint `jsPlugins` 載入, 每條規則都有獨立測試檔.
- 最大優勢是`可機械阻擋`: 規則是 lint error, 不靠模型自律; 例如 `require-safety-comment-for-type-assertion` 要求每個非 `as const` 的 assertion 旁有 `SAFETY` 註解說明不變量, `no-module-mocking` 禁用 `vi.mock` / `jest.mock` 改用真實 dependency seam.
- 最大限制是`作者自己建議改用別的`: README 與 skill 開頭都寫 "Prefer `cloudflare/oxlint-config` over anti-slop", 因為後者已採納多數規則, 由 Cloudflare 與 Vite 團隊維護, 並有 type-aware backend; anti-slop 只用 ESTree + lexical scope, 不做跨檔型別推論.
- 設計為 vendor 而非依賴: 無 npm 套件, 複製進 `tools/oxlint/anti-slop/` 後由使用的 repo 自行維護; `install-anti-slop` skill 負責首次複製與日後三方合併更新.
- 建議 `不採用` anti-slop 本身, `觀望` `@cloudflare/oxlint-config`: 本 workspace 以 Go 為主, TS 專案 (前端, VS Code extension) 要加嚴格 lint 時, 先評估 Cloudflare 的 preset; 只有需要其未涵蓋的規則 (例如 Effect 規則) 才 vendor anti-slop.

## 它是什麼 (What is it)

| 部分 | 內容 |
| --- | --- |
| `src/index.ts`, `src/rules/` | 18 條 generic rule (`ls src/rules` 排除 test 後 18 個檔) 與對應 `*.test.ts` |
| `src/effect/` | 5 條 Effect rule, 另一個 plugin entry, 只在直接依賴 Effect 的 repo 啟用 |
| `skills/install-anti-slop/` | `SKILL.md` (130 行), `scripts/install.mjs`, `assets/anti-slop/` (src 的同步複本), `references/update.md` |
| `package.json` | 依賴 `@oxlint/plugins` 1.78.0 (exact), dev: `oxlint` 1.78.0, `tsx`, `typescript` 7.0.2 |

規則分類 (README `Rules`):

- 型別證據: `no-unknown-parameters`, `no-unknown-returns`, `no-unknown-type-aliases`, `no-object-parameters`, `no-unsafe-dictionary-type`, `no-known-value-widening`, `no-widen-then-assert`, `no-chained-type-assertions`, `require-safety-comment-for-type-assertion`, `no-runtime-typeof` (改用 boundary parsing)
- 執行期與反射: `no-reflect-get`, `no-reflect-apply`
- 效能慣例: `no-array-filter-map` (改用 iterator helpers), `no-reduce-accumulator-copy`, `no-conditional-empty-object-spread`
- 測試: `no-module-mocking`
- 可讀性: `require-readable-spacing` (唯一有 autofix 的空行規則), `no-shape-in-symbol-names`

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 規則精準度 | 每條規則明列涵蓋與不涵蓋的範圍, 有測試 | 無 type checker, 跨檔型別不推論 | 偏保守, 漏報多於誤報 |
| 安裝與相依 | 只依賴 Oxlint, install script 只用 `node:fs` | 需 exact 對齊 Oxlint 版本, vendor 後自行維護 | 成本可控 |
| 替代方案 | Effect 規則是獨有的 | 作者明言改用 `cloudflare/oxlint-config` | 先看替代 |
| 適用性 | 對 agent 生成的 TS 很有約束力 | 規則很主觀 (禁 `unknown` 參數, 禁 mocking) | 需團隊共識 |
| 維護活躍度 | 38 commits, 2026-11 仍有 push | 36 open issues + PR, 作者推薦遷出 | 逐步退場 (`推論`) |

### 規則精準度

- 證據: README `Analysis boundaries` (README:141-143) "The rules use Oxlint's ESTree and lexical-scope APIs rather than a TypeScript type checker... do not infer imported type definitions or cross-file call signatures"; `no-array-filter-map` 段落說明 unknown receiver (import 的 factory 結果, 未標註參數) 不會被推論.
- 優勢: 每條規則文件都寫明哪些情況刻意不報 (例如 `as const` 鏈, `T extends Record<string, unknown>` 約束), 誤報低.
- 劣勢: 只能抓同檔可見的證據, 跨模組的 widening 會漏.
- 結論: 當 agent 產碼的第一道防線足夠, 不能取代 `tsc` 嚴格模式.

### 安裝與相依

- 證據: `skills/install-anti-slop/scripts/install.mjs:2-4` 只 import `node:fs`, `node:path`, `node:url`; SKILL.md "The script refuses to replace an existing destination"; README `Manual local installation` 要求 `@oxlint/plugins` 與 Oxlint 版本完全相同.
- 優勢: 無網路, 不覆蓋既有安裝; 更新流程用三方合併保留本地修改 (`references/update.md`).
- 劣勢: Oxlint 升版時 vendored plugin 要一起改; `ignorePatterns` 需手動加入各 agent 目錄 (`.claude/**`, `.codex/**` 等).
- 結論: 安裝本身安全, 長期維護成本在使用者.

### 替代方案

- 證據: README:8 與 `skills/install-anti-slop/SKILL.md` `[!IMPORTANT]` 區塊; `cloudflare/oxlint-config` README: "builds on @nkzw/oxlint-config and adds rules for type safety, promise handling, and type-only imports", 以 npm `@cloudflare/oxlint-config` 發布, 用 `tsrs` 做 type-aware backend; 358 stars, Apache-2.0, last push 2026-11-27 (2026-12-03 via GitHub API).
- 優勢: anti-slop 的 Effect 規則群 (`no-manual-tag-comparison`, `prefer-effect-match` 等) 在 Cloudflare preset 中是否存在 `未知`.
- 劣勢: 主規則已被更有維護保障的 preset 吸收.
- 結論: 新專案先評估 Cloudflare preset.

### 適用性

- 證據: README 開頭 "It reflects my preferences and taste rather than attempting to be a universal coding standard"; `no-module-mocking` 要求以真實 dependency seam 取代 mock; `no-shape-in-symbol-names` 禁止名稱含 `shape`.
- 優勢: 規則方向 (邊界 parsing, 明確不變量註解, 不 mock module) 與本 workspace 偏好的"證據先行"一致 (`推論`).
- 劣勢: 部分規則是個人品味 (`no-shape-in-symbol-names`), 直接全開會與既有程式碼大量衝突.
- 結論: 挑規則啟用, 不要全開.

### 維護活躍度

- 證據: 38 commits, last push 2026-11-20, 36 open issues + PR, 無 release (2026-12-03 via GitHub API).
- 優勢: 規則都有測試, `pnpm check` 串 lint, test, typecheck, skill assets 同步檢查.
- 劣勢: 作者已把使用者導向 Cloudflare preset, 本 repo 未來重心不明 (`推論`).
- 結論: 視為參考實作.

## 細節 (Details)

```bash
npx skills add dmmulroy/anti-slop --skill install-anti-slop
# 然後請 agent "install anti-slop in this repo"
```

- 手動安裝: 複製 `src/` 到 `tools/oxlint/anti-slop/`, 在 `oxlint.config.ts` 的 `jsPlugins` 註冊並逐條開 rule (README 有完整設定範例).
- 本機現況: 未安裝 (2026-12-03 `ls ~/.claude/skills ~/.agents/skills` 確認).

## 相關參考 (References)

- [cloudflare/oxlint-config](https://github.com/cloudflare/oxlint-config) — 作者推薦的替代 preset
- [anti-slop (elithrar)](../writing/anti-slop.md) — 同名, 但處理英文 prose
- [impeccable](../design/impeccable.md) — design 類同樣以確定性規則 (62 條, Rust) 擋 slop, 概念上最接近本工具
