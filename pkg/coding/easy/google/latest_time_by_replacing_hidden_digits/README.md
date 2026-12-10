---
platform: leetcode
level: easy
company: google
number: LC-1736
time_complexity: easy O(1440) -> hard O(1)
space_complexity: easy O(1) -> hard O(1)
---

# Latest Time by Replacing Hidden Digits (時鐘通配符最大有效時間)

> **商業類比**: 裝置日誌的時間戳部分位數遺失 (`?`), 在合法 24 小時制前提下推估 "最晚可能" 的發生時間, 用於保守的逾時判定.

## Problem

給定格式為 `"HH:MM"` 的字串 `clockPattern`, 部分數字為 `'?'`. 把每個 `'?'` 換成數字, 使結果是合法的 24 小時制時間 (`00:00` 到 `23:59`) 且盡量晚. 保證至少有一種合法填法.

### Signature

```go
func MaximumTime(clockPattern string) string
```

### Constraints

- `len(clockPattern) == 5`, `clockPattern[2] == ':'`
- 其餘位置為 `'0'`-`'9'` 或 `'?'`

### Worked Example

- `clockPattern = "2?:?0"` -> `"23:50"`

```mermaid
flowchart LR
    H0{"hour tens '?'"} -->|"hour ones in 4-9"| One["fill '1'"]
    H0 -->|"hour ones in 0-3 or '?'"| Two["fill '2'"]
    H1{"hour ones '?'"} -->|"hour tens == '2'"| Three["fill '3'"]
    H1 -->|"otherwise"| Nine["fill '9'"]
    M0{"minute tens '?'"} --> Five["fill '5'"]
    M1{"minute ones '?'"} --> NineM["fill '9'"]
```

## 解題口訣

> **口訣:** 由高位到低位貪心填最大值: 小時十位看個位決定填 2 或 1, 個位看十位為 2 時上限 3 否則 9; 分鐘十位上限 5, 個位上限 9.

## Data Structures

| 資料結構 | 儲存內容 | 適用原因 | 操作成本 |
| --- | --- | --- | --- |
| `[5]byte` | 可就地改寫的時間字元 | 長度固定, 直接按位填寫 | $O(1)$ |
| 規則表 (程式分支) | 每一位在前後位約束下的最大值 | 高位優先的貪心, 決定後不需回溯 | $O(1)$ |

## Solving Direction

1. 時間比較由高位到低位, 高位越大結果越晚, 所以從小時十位開始貪心填最大合法值.
2. 唯一的耦合在小時兩位: 十位能否填 `2` 取決於個位是否 $\le 3$; 個位上限取決於十位是否為 `2`.
3. 分鐘兩位互相獨立: 十位上限 `5`, 個位上限 `9`.
4. 暴力枚舉 1440 個時間由晚到早比對樣式也能過, 但貪心是 $O(1)$ 且不必掃描.

## Sub-problems

1. **小時填值**: `HourFiller` (`hour_filler.go`), 依彼此約束填小時十位與個位, $O(1)$.
2. **分鐘填值**: `MinuteFiller` (`minute_filler.go`), 獨立填分鐘十位與個位, $O(1)$.
3. **暴力基準 (oracle)**: `EnumeratingResolver` (`enumerating_resolver.go`), 由 `23:59` 倒數找第一個符合樣式的時間, $O(1440)$.

## Composition

`GreedyTimeResolver` (`latest_time_by_replacing_hidden_digits.go`) 實作 `TimeResolver` 介面 (`time_resolver.go`), 依序呼叫 `HourFiller` 與 `MinuteFiller`; `EnumeratingResolver` 是同介面的另一個實作.

```mermaid
flowchart LR
    Iface["TimeResolver (interface)"] --> Greedy["GreedyTimeResolver (entry)"]
    Iface --> Enum["EnumeratingResolver (oracle)"]
    Greedy --> Hour["HourFiller (digits 0-1)"]
    Greedy --> Minute["MinuteFiller (digits 3-4)"]
```

- **變體替換**: 若改成 "最早時間", 只需替換兩個 filler 的填值規則 (全部填 `0`, 小時十位視個位而定), resolver 不變.

## Edge Cases

- 全部未知 `"??:??"` -> `"23:59"`.
- 小時個位 $\ge 4$ 時十位只能填 `1` (例如 `"?4:??"` -> `"14:59"`).
- 小時十位為 `0` 或 `1` 時個位可填 `9` (例如 `"0?:3?"` -> `"09:39"`).
- 沒有任何 `'?'`: 原樣回傳.
- 全部 1440 個時間 x 16 種遮罩: greedy 與 enumerating 結果一致.
