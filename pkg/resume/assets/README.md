# assets

特定版本輸出依類型分資料夾, 每個版本同時保留 `.md` 原稿與 `.pdf` 成品.

| 資料夾 | 檔名 |
| --- | --- |
| `resume/` | `Resume[-<company>]-<date>.{md,pdf}` |
| `coverletter/` | `<jd_stem>.coverletter-<date>.{md,pdf}` (JD 旁有同名 symlink) |
| `reference/` | `Reference[-<company>]-<date>.{md,pdf}` |

- `<company>`: kebab-case, 通用版省略 (例 `Resume-2026-12-22.pdf`).
- `<date>`: `YYYY-MM-DD`, 產出當日.
- 範例: `coverletter/engineering_director.org_identity.coverletter-2026-12-22.md` + `.pdf`.
