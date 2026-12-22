# assets

特定版本輸出依類型分資料夾, 每個版本同時保留 `.md` 原稿與 `.pdf` 成品.

| 資料夾 | 檔名 |
| --- | --- |
| `resume/` | `Resume[-<company>]-<date>.{md,pdf}` |
| `reference/` | `Reference[-<company>]-<date>.{md,pdf}` |

- `<company>`: kebab-case, 通用版省略 (例 `Resume-2026-12-22.pdf`).
- `<date>`: `YYYY-MM-DD`, 產出當日.
- 針對單一 JD 的 cover letter 與客製化履歷不放這裡, 存在 JD 旁 (`job-analyze` 的 Customize).
