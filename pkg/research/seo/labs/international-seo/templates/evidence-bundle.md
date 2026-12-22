# 國際 SEO Evidence Bundle

此 template 用於一次市場／page group 的發布、修復或回滾決策。合成 lab 練習只能填
`evidence_mode=synthetic_fixture`；production 資料須移除私有 URL、cookie、IP、使用者資料
及未授權 Search Console export。

## 1. Decision identity

| 欄位 | 值 |
| --- | --- |
| `decision_id` | `<fill>` |
| `evidence_mode` | `synthetic_fixture`／`production` |
| `page_group_id` | `<fill>` |
| `market` | `<fill>` |
| `registry_version` | `<fill>` |
| `workspace_snapshot` | `<fill>` |
| `content_owner` | `<fill>` |
| `technical_owner` | `<fill>` |
| `reviewed_at` | `<ISO-8601>` |

## 2. Baseline and hypothesis

`症狀：`<fill>

`單一根因假設：`<fill>

`不在本次主張範圍：`<fill>

## 3. Automated gate

| Gate | 狀態 | Evidence reference | 限制 |
| --- | --- | --- | --- |
| Broken exact diagnostics | `PASS`／`FAIL` | `<stdout + exit>` | 只證明 negative test |
| Fixed zero diagnostics | `PASS`／`FAIL` | `<stdout + exit>` | 只證明 fixture invariant |
| Rollback zero diagnostics | `PASS`／`FAIL` | `<stdout + exit>` | 不代表搜尋結果已回復 |
| Fixed／rollback byte parity | `PASS`／`FAIL` | `<diff output>` | 只比較 lab artifact |
| Docs verifier | `PASS`／`FAIL` | `<stdout + exit>` | 不驗證 live Google 結果 |

## 4. Diagnostic ledger

| `CODE|subject` | Observation | Violated contract | Root cause | Minimum fix | Owner |
| --- | --- | --- | --- | --- | --- |
| `<fill>` | `<fill>` | `<fill>` | `<fill>` | `<fill>` | `<fill>` |

不得只修改 golden set、expected registry 或 verifier 來消除 diagnostic。

## 5. Manual gate

| Gate | 狀態 | Reviewer／source | Evidence time | 限制 |
| --- | --- | --- | --- | --- |
| 同語言近重複內容等價性 | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | `<fill>` |
| 翻譯與主要內容語言 | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | `<fill>` |
| 產品、價格、供應、付款與 CTA | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | `<fill>` |
| 法規與市場責任 | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | `<fill>` |

## 6. Live gate

| Gate | 狀態 | Observation | Captured at | 不能推論 |
| --- | --- | --- | --- | --- |
| Production GET／rendered response | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | Google 已採用 |
| 跨地區 request matrix | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | 真 Googlebot 行為 |
| Verified crawler log | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | 所有抓取或索引 |
| URL Inspection indexed data | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | 目前 production response |
| URL Inspection live test | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | Google-selected canonical |
| 固定搜尋情境與市場 outcome | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` | `<fill>` | `<fill>` | 未觀測市場或因果效果 |

## 7. Rollback drill

| 欄位 | 值 |
| --- | --- |
| `last_known_good` | `<fill>` |
| `rollback_trigger` | `<fill>` |
| `restore_action` | `<fill>` |
| `cache_purge_or_expiry` | `<fill>` |
| `technical_reverification` | `PASS`／`FAIL` |
| `search_recovery_observation` | `PASS`／`FAIL`／`HOLD`／`NOT_AVAILABLE` |
| `recovery_latency` | `<fill>` |

## 8. Decision

`決策：` `GO`／`HOLD`／`ROLLBACK`／`STOP`

`理由：`<fill>

`未解風險：`<fill>

`下一個觀察時間與門檻：`<fill>

Automated `PASS` 不得覆蓋 manual 或 live `HOLD`；缺資料不可填成零。
