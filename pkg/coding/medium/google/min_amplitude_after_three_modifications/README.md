---
platform: leetcode
level: medium
company: google
number: LC-1509
time_complexity: easy O(N log N) -> hard O(N)
space_complexity: easy O(N) -> hard O(1)
---

# Minimum Amplitude after Three Modifications (修改至多三次的最小極差)

> **商業類比**: 感測器讀數中允許人工校正至多 3 筆離群值, 求校正後全體讀數的最小波動區間 (max - min).

## Problem

給定整數陣列 `nums`. 每次操作可以把任一元素改成任意整數. 至多操作 3 次後, 求 `max(nums) - min(nums)` 的最小值.

### Signature

```go
func MinAmplitude(nums []int) int
```

### Constraints

- $1 \le N \le 10^5$
- $-10^9 \le \text{nums}[i] \le 10^9$

### Worked Example

- `nums = [1, 5, 0, 10, 14]`, 排序後 `[0, 1, 5, 10, 14]`
- 4 種刪除組合中, 刪掉最大的 3 個 (`5, 10, 14`) 剩 `[0, 1]`, 極差最小
- 輸出: `1`

```mermaid
flowchart LR
    Sorted["sorted: 0 1 5 10 14"] --> K0["drop 0 small + 3 large: 1 - 0 = 1"]
    Sorted --> K1["drop 1 small + 2 large: 5 - 1 = 4"]
    Sorted --> K2["drop 2 small + 1 large: 10 - 5 = 5"]
    Sorted --> K3["drop 3 small + 0 large: 14 - 10 = 4"]
    K0 --> Best["min = 1"]
```

## 解題口訣

> **口訣:** 改三個極端值等價於刪去前 k 小與後 3-k 大, 只需找出前 4 小與前 4 大並枚舉 4 種組合取最小極差.

## Data Structures

| 資料結構 | 儲存內容 | 適用原因 | 操作成本 |
| --- | --- | --- | --- |
| `[4]int` 最小邊界 (遞增) | 全體最小的 4 個值 | 刪除組合只會碰到前 4 小 | 每次插入 $O(4)$ |
| `[4]int` 最大邊界 (遞增) | 全體最大的 4 個值 | 刪除組合只會碰到前 4 大 | 每次插入 $O(4)$ |
| 排序副本 `[]int` (基準解) | 完整排序陣列 | 實作最直觀, 用來交叉驗證 | $O(N \log N)$ |

## Solving Direction

1. 修改一個值最好的做法是把它改成剩餘區間內的值, 等價於 "刪除" 它; 被刪的必定是極端值.
2. 3 次刪除只能分配成 `k` 個最小 + `3 - k` 個最大, $k \in \{0,1,2,3\}$, 共 4 種組合.
3. 組合 $k$ 的極差 = 第 $k$ 小 (0-indexed) 到第 $k$ 大 (由前 4 大遞增排列取索引 $k$) 的差.
4. $N \le 4$ 時全部改成同一值, 答案 0. 只需要前 4 小與前 4 大, 單遍掃描即可達成 $O(N)$, 不必整體排序.

## Sub-problems

1. **收集邊界值**: `BoundaryCollector` 介面 (`boundary_collector.go`), 回傳遞增的前 4 小與前 4 大.
    - `SortingCollector` (`sorting_collector.go`): 排序副本後取頭尾, $O(N \log N)$ / $O(N)$.
    - `SinglePassCollector` (`single_pass_collector.go`): 單遍維護兩個長度 4 的有序陣列, $O(N)$ / $O(1)$.
2. **評估刪除組合**: `RemovalPlanEvaluator` (`removal_plan_evaluator.go`), 枚舉 4 種 `k`, 取極差最小者, $O(1)$.

## Composition

`AmplitudeMinimizer` (`min_amplitude_after_three_modifications.go`) 先處理 $N \le 4$, 再把 collector 的輸出交給 evaluator.

```mermaid
flowchart LR
    Entry["AmplitudeMinimizer (entry)"] -->|"N > 4"| Collector["BoundaryCollector (interface)"]
    Collector --> Sorting["SortingCollector O(N log N)"]
    Collector --> SinglePass["SinglePassCollector O(N)"]
    Collector -->|"smallest[4], largest[4]"| Evaluator["RemovalPlanEvaluator"]
    Evaluator -->|"min over k = 0..3"| Entry
```

- **變體替換**: 若允許修改次數改為 `modifyCount`, 把兩個邊界陣列長度改成 `modifyCount + 1`, evaluator 的枚舉上限同步調整.

## Edge Cases

- $N \le 4$: 回傳 0 (包含 $N = 1$).
- 重複值 (例如 `[6, 6, 0, 1, 1, 4, 6]`): 前 4 小 / 前 4 大可以重疊同值.
- 負數與 $\pm 10^9$ 極值: 差值最大 $2 \times 10^9$, Go `int` 為 64-bit 不會溢位.
- 所有值相同: 回傳 0.
- $N = 10^5$ 隨機輸入: 兩個 collector 結果一致.
