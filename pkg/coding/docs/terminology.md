# 術語表 (Terminology)

本檔定義 `coding/` 專案中演算法與資料結構的核心術語、符號與約定。

## 演算法與資料結構 (Algorithms & Data Structures)

| 術語 (Term) | 縮寫 (Abbr.) | 定義與說明 (Definition & Description) |
| --- | --- | --- |
| Single-Source Shortest Path | SSSP | 單源最短路徑問題，在帶權圖中計算由給定起點至其餘所有節點的最短距離。常用演算法為 Dijkstra。 |
| Disjoint Set Union | DSU | 并查集 / 互斥集，支援接近常數時間 $O(\alpha(N))$ 的集合合併 (`Union`) 與集合代表查詢 (`Find`)。 |
| Prefix Tree | Trie | 前綴樹 / 字典樹，用於字串快速檢索、前綴計數與位元異或運算優化。 |
| Unbounded Knapsack | - | 完全背包問題，每種物品或面額供給量無窮，計算給定容量下的極值或組合數。 |
| Difference Array | - | 差分陣列，用於以 $O(1)$ 時間標記區間更新 $[l, r] \pm k$，後續以前綴和 $O(N)$ 還原陣列。 |
| Binary Lifting | - | 倍增法，預處理 $2^k$ 級祖先跳躍表，使樹上最近公共祖先 (LCA) 與距離查詢降至 $O(\log N)$。 |
| Lowest Common Ancestor | LCA | 最近公共祖先，樹上兩節點所有共同祖先中深度最深者。 |
| Network Flow | - | 網絡流問題，在具有容量限制的有向圖中計算從源點 (Source) 到匯點 (Sink) 的最大可行流。常用演算法為 Dinic。 |
| Priority Queue | PQ | 優先隊列 / 堆積 (Heap)，支援在 $O(\log N)$ 內插入元素與取出當前極值。 |
| Doubly Linked List | DLL | 雙向鏈結串列，每個節點保存前後指針，支援 $O(1)$ 節點增刪與順序調整（如 LRU 快取）。 |
| Binary Trie | - | 二進位字典樹，以 0/1 位元分支構建前綴樹，用於以 $O(\text{bits})$ 檢索數組元素的最大 XOR 值。 |
| Traveling Salesperson Problem | TSP | 旅行推銷員問題，在給定圖中尋找訪問所有頂點恰好一次並返回起點的最小權重漢米爾頓迴路。 |
| Strongly Connected Components | SCC | 強連通分量，有向圖中任兩節點皆可互相抵達的最大子圖。常用 Tarjan 或 Kosaraju 演算法以 $O(V+E)$ 求解。 |
| Level Graph | - | 分層圖，在殘量網絡中由源點出發經 BFS 標記的最短路 DAG，僅保留嚴格向下一層推進的有向邊。 |
| Blocking Flow | - | 阻塞流，在分層圖中若任何由源點到匯點的路徑上皆至少有一條邊飽和（Capacity 耗盡），稱當前流為阻塞流。 |
| Current-Arc Optimization | - | 當前弧優化，Dinic 演算法中透過指標跳過同一輪內已無殘量或已確認為死路的邊，保證單輪 DFS 複雜度為 $O(VE)$。 |

## 公司歸屬白名單 (Company Attribution Whitelist)

題目 `README.md` 的 YAML frontmatter `company` 欄位只接受下列拼寫, 全部小寫無空格無標點. 新增條目時請同步更新本表, 確保 `grep '^company:' -r` 反查結果可唯一識別.

| Canonical Slug | 對應公司 |
| --- | --- |
| `google` | Google / Alphabet |
| `meta` | Meta (Facebook) |
| `amazon` | Amazon |
| `netflix` | Netflix |
| `microsoft` | Microsoft |
| `apple` | Apple |
| `uber` | Uber |
| `airbnb` | Airbnb |
| `linkedin` | LinkedIn |
| `twitter` | Twitter / X |
| `stripe` | Stripe |
| `dropbox` | Dropbox |
| `bytedance` | ByteDance / TikTok |
| `tcs` | Tata Consultancy Services |
| `infosys` | Infosys |
| `accenture` | Accenture |
| `nvidia` | NVIDIA |
| `salesforce` | Salesforce |
| `oracle` | Oracle |
| `ibm` | IBM |
| `visa` | Visa |
| `govtech` | GovTech Singapore |
| `citadel` | Citadel / Citadel Securities |
| `hrt` | Hudson River Trading |
| `jumptrading` | Jump Trading |
| `optiver` | Optiver |
| `grab` | Grab |

題目無明確公司歸屬時, **整個 `company` key 不寫** (不可寫 `null` 或 `general`), 平台欄位此時為 `general`.

## Source Platform vs Company (獨立欄位)

YAML frontmatter 裡 `platform` 與 `company` 是兩個`互相獨立`的欄位, 兩者可以同時存在:

| 欄位 | 角色 | 例子 |
| --- | --- | --- |
| `platform` | 題目原始出處 (題庫來源) | `leetcode`, `hackerrank`, `general` |
| `company` | 該題被指認為哪家公司面試題 | `meta`, `google`, `amazon` |

兩者關係:

- `platform` 永遠必填, 是題目的物理來源. 沒有可考來源時填 `general`.
- `company` 選填. 有公司歸屬時填 slug, 無時整個 key 不寫. 不可寫 `company: null`, `company: general`, `company: unknown`.
- 同一題可以同時有 `platform: leetcode` 與 `company: meta` (例如 LRU Cache 同時在 LeetCode 與 Meta 面試出現).
- 資料夾第二層 (`<level>/<tag>/<question>/`) 採用 `company` > `platform` > `general` 的優先序決定 `tag`. 同一題即使兩個欄位都有, 資料夾中只會出現 `tag = company` 那一條路徑; `platform` 仍是 frontmatter 內的 metadata, 之後可用 `grep '^platform:' -r` 反查.

題庫來源若來自 Interview Query / Pramp / Educative / Coursera 等非主流平台, 因不在 `platform` 白名單內, 一律視為 "無 source platform", 走 `general` tag.
