---
platform: hackerrank
level: medium
company: govtech
number: LC-348
time_complexity: easy O(N x N) -> hard O(1)
space_complexity: easy O(N x N) -> hard O(N)
---

# Tic-Tac-Toe

- Business analogy: In a real-time multiplayer game server, an $N \times N$ board must validate moves, prevent overwriting occupied cells, and detect row/column/diagonal wins or draws in $O(1)$ time per move without rescanning the entire board.

## Problem

Design an $N \times N$ Tic-Tac-Toe game engine supporting move validation, win detection, and draw detection.

- **Conditions**:
  - Two players: `1` (adds `+1`) and `2` (adds `-1`).
  - A move `(row, col, player)` is invalid if out of bounds, the cell is already occupied, `player` is not `1` or `2`, or the game has already ended.
  - A player wins immediately when any row, column, main diagonal (`row == col`), or anti-diagonal (`row + col == boardSize - 1`) reaches `+boardSize` or `-boardSize`.
  - If all `boardSize * boardSize` cells are filled with no winner, the game state is `Draw`.
- **Flow**:
  1. Validate `(row, col, player)` and check game status is `InProgress`.
  2. Mark `board[row][col] = player` and increment `moveCount`.
  3. Update `rowCounts[row]`, `colCounts[col]`, and (if applicable) `diagCount` and `antiDiagCount` by `delta` (`+1` or `-1`).
  4. Check if any updated counter has absolute value equal to `boardSize` -> return `Winner1` or `Winner2`; else if `moveCount == boardSize * boardSize` -> return `Draw`; else `InProgress`.
- **What It Looks For**: Game status after each move (`InProgress`, `Player1Won`, `Player2Won`, `Draw`) and an error if the move is illegal.

### Signature

```go
type GameStatus int

func NewTicTacToe(boardSize int) (*TicTacToe, error)
func (g *TicTacToe) Move(row int, col int, player int) (GameStatus, error)
```

### Constraints

- $1 \le \text{boardSize} \le 100$
- $0 \le \text{row}, \text{col} < \text{boardSize}$
- $\text{player} \in \{1, 2\}$

### Worked Example

`boardSize = 3`: Player 1 plays `(0,0)`, Player 2 plays `(0,2)`, Player 1 plays `(1,1)`, Player 2 plays `(1,2)`, Player 1 plays `(2,2)`.

```mermaid
flowchart LR
    M1["P1 (0,0): diag=1"] --> M2["P2 (0,2): col[2]=-1"]
    M2 --> M3["P1 (1,1): diag=2"]
    M3 --> M4["P2 (1,2): col[2]=-2"]
    M4 --> M5["P1 (2,2): diag=3 == boardSize -> Player1Won"]
```

## 解題口訣

> **口訣:** 玩家一記 `+1`, 玩家二記 `-1`, 落子後更新對應列, 行與對角線累加器, 任一累加器絕對值達 `boardSize` 即勝出.

## Sub-problems

1. $O(1)$ counter tracker for rows, columns, and diagonals -> `line_counters.go` (`LineCounters`), $O(1)$ time, $O(N)$ space.
2. Board state, move validation, and game lifecycle -> `tic_tac_toe.go` (`TicTacToe`), $O(1)$ time, $O(N^2)$ space for occupancy grid.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `LineCounters` (`rowCounts`, `colCounts`, `diagCount`, `antiDiagCount`) | Signed net score per line | Checks win condition in $O(1)$ per move instead of $O(N)$ or $O(N^2)$ | $O(N)$ space, $O(1)$ update |
| `[][]int` (`occupancy`) | Player ID (`0`, `1`, `2`) per cell | Rejects duplicate moves on occupied cells in $O(1)$ | $O(N^2)$ space |

## Solving Direction

- Scanning the entire board on every move takes $O(N^2)$ per turn.
- Assigning `+1` to Player 1 and `-1` to Player 2 means a line is won if and only if its signed sum reaches `±boardSize`.
- Separating `LineCounters` from `TicTacToe` keeps occupancy/validation cleanly isolated from win-line arithmetic.

## Composition

```mermaid
flowchart LR
    Client["Client / Game Loop"] --> Game["TicTacToe.Move"]
    Game --> Occupancy["occupancy[row][col] Check"]
    Game --> Counters["LineCounters.RecordMove"]
    Counters --> Status["GameStatus (InProgress / Won / Draw)"]
```

## Edge Cases

- Out-of-bounds `(row, col)` -> returns error.
- Moving onto an already occupied cell -> returns error.
- Moving after a winner is already declared -> returns error.
- Full board without a winner -> returns `Draw`.
- `boardSize = 1` -> first move immediately wins.
