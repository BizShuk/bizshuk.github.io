# Level Map (平台難度 → easy / medium / hard)

`solving-coding-questions` skill 要求題目 frontmatter `level` 必須是 `easy | medium | hard`
三者之一. 各評測平台原生 scale 與本專案的 canonical scale 不同, 本檔是唯一對映來源.

## 一、各平台原生 scale 對映 (Platform-Specific Lookup)

| 平台 (Platform) | 原生 scale (Native) | → `easy` | → `medium` | → `hard` |
| --- | --- | --- | --- | --- |
| LeetCode | `easy / medium / hard` | `easy` | `medium` | `hard` |
| HackerRank (Practice > Algorithms) | `easy / medium / hard / expert` | `easy` | `medium` | `hard`, `expert` |
| HackerRank (Problem Solving track) | `intermediate / advanced` | — | `intermediate` | `advanced` |
| HackerRank (其它 tracks) | `easy / medium / hard` | `easy` | `medium` | `hard` |
| Codeforces (rating) | `< 1300` | `1300–1899` | `≥ 1900` | — |
| Codeforces (gym / round) | `div2_a / div2_b` | `div2_c / div2_d` | `div2_e+`, `div1_*` | — |
| AtCoder (color) | `gray / green / brown` | `cyan / blue` | `yellow / orange` | `red+` |
| AtCoder (ABC) | `A / B` | `C / D` | `E / F` | — |
| AtCoder (ARC / AGC) | `A` | `B / C` | `D+` | — |
| Kattis (difficulty) | `1.0–2.9` | `3.0–4.9` | `5.0–10.0` | — |
| TopCoder (SRM) | `div2_easy` | `div2_med`, `div1_easy` | `div1_med`, `div1_hard` | — |
| InterviewBit | `easy / medium / hard` | `easy` | `medium` | `hard` |
| 其它 (Pramp, Interview Query, Educative, Coursera) | 標題自帶 level | 標題寫 `easy` 或 1 顆星 | 標題寫 `medium` 或 2 顆星 | 標題寫 `hard` 或 3+ 顆星 |

### HackerRank 的兩個 scale 系統

HackerRank 同時存在兩套難度, **必須先判斷題目出處**:

1. **Practice > Algorithms** (`easy / medium / hard / expert`) — 題目篩選器上的難度. 對映直接.
2. **Practice > Problem Solving > Intermediate / Advanced** — 是 "skill certification" track
   的章節名, 不是題目難度. 兩個章節都包含難度 `easy / medium / hard` 的題目, 必須依題目
   本身的難度 (而非 track 名) 判斷. 若題目沒給難度, 預設 `intermediate` → `medium`,
   `advanced` → `hard`.

## 二、語意判斷矩陣 (Semantic Fallback)

若題目來源平台不在上表 (或乾脆沒有平台, 例如口述面試題), 依題目`本身的特性`判斷:

| 維度 (Dimension) | `easy` | `medium` | `hard` |
| --- | --- | --- | --- |
| 輸入規模 n | `n ≤ 10³` | `n ≤ 10⁴ – 10⁵` | `n ≤ 10⁵ – 10⁶+` |
| 解題資料結構數 | 1 個 (array, hash, two-pointer) | 2 個, 或 1 個需特殊操作 (sliding window, BFS/DFS, simple DP) | 2+ 個, 或需進階結構 (segment tree, BIT, union-find w/ path compression, suffix array, binary lifting) |
| 演算法技巧 | 直接套公式, 一層迴圈 | 兩個迴圈 + 一個輔助結構 | 多層巢狀 / 分治 / 狀態壓縮 / 圖論進階 |
| 題目敘述 | 一句話, 一個例子, 三個邊界條件 | 多段, 一張圖, 五個邊界條件 | 多段, 多張圖, 多個延伸追問 |
| 實作行數 (本專案) | ≤ 30 行 (.go 不含測試) | 30–80 行 | 80+ 行, 或拆 2 個以上 .go 檔 |

### 模糊地帶 (Borderline)

題目落於兩個 level 之間時, 取**較高**那一個. 例外: 題目屬於「單一進階結構但規模不大」時
(如 LRU Cache 是 hash + doubly linked list 但 n ≤ 10⁴), 仍可判為 `medium`, 因實作複雜度
比資料結構複雜度更值得參考.

### 典型誤判防呆 (Common Misjudgment)

| 看起來像 (Looks like) | 應該是 (Actually) | 原因 |
| --- | --- | --- |
| Two Sum, Valid Parentheses, Reverse Linked List | `easy` | 一個 hash 或單一指標 |
| Group Anagrams, Number of Islands, Top K Frequent | `medium` | canonical key + 圖遍歷 |
| Word Ladder, Max Flow, Bitmask DP (TSP) | `hard` | BFS + wildcard / Dinic / 2ⁿ 狀態 |
| 樹 LCA (兩節點, 無升級) | `medium` | 一個 DFS + parent map |
| 樹 LCA (多次查詢, 線上) | `hard` | Binary lifting 或 Tarjan offline |

## 三、使用方式 (How To Apply)

1. `solving-coding-questions` skill 在 `Step 1` 寫 README frontmatter 時, 先查本表.
2. 平台在第一節表內 → 直接採用對映值.
3. 平台不在表內, 或無平台 → 走第二節語意判斷.
4. 仍無法決定 → 預設 `medium`, 並在 README 內備註一句 "level 暫定 medium, 待 user 確認".
5. 任何新增平台或新規則 → 同步更新本檔, 並在 `docs/memory/<date>-level-map-update.md` 留下決策記錄.

## 四、變更紀錄 (Change Log)

| Date | Change | Source |
| --- | --- | --- |
| 2026-09-20 | 初版: HackerRank (兩套) / LeetCode / Codeforces / AtCoder / Kattis / TopCoder / InterviewBit 對映表 + 語意判斷矩陣 | 2026-09-20 level 收斂決策 |
