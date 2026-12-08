package main

import (
	"errors"
	"fmt"
)

// GameStatus represents the current state of a Tic-Tac-Toe match.
type GameStatus int

const (
	InProgress GameStatus = iota
	Player1Won
	Player2Won
	Draw
)

// String returns a human-readable label for GameStatus.
func (s GameStatus) String() string {
	switch s {
	case InProgress:
		return "InProgress"
	case Player1Won:
		return "Player1Won"
	case Player2Won:
		return "Player2Won"
	case Draw:
		return "Draw"
	default:
		return "Unknown"
	}
}

// TicTacToe [Board State & Validation] manages board occupancy, move validation, and O(1) win detection.
type TicTacToe struct {
	boardSize int
	occupancy [][]int
	counters  *LineCounters
	moveCount int
	status    GameStatus
}

// NewTicTacToe initializes a boardSize x boardSize Tic-Tac-Toe board.
func NewTicTacToe(boardSize int) (*TicTacToe, error) {
	if boardSize <= 0 {
		return nil, errors.New("boardSize must be positive")
	}
	occupancy := make([][]int, boardSize)
	for row := 0; row < boardSize; row++ {
		occupancy[row] = make([]int, boardSize)
	}
	return &TicTacToe{
		boardSize: boardSize,
		occupancy: occupancy,
		counters:  NewLineCounters(boardSize),
		status:    InProgress,
	}, nil
}

// Status [Board State & Validation] returns the current GameStatus.
func (g *TicTacToe) Status() GameStatus {
	return g.status
}

// Move [Board State & Validation] places a mark for player (1 or 2) at (row, col) and returns the updated GameStatus.
func (g *TicTacToe) Move(row int, col int, player int) (GameStatus, error) {
	// [Move Legality & Bounds Validation]
	if g.status != InProgress {
		return g.status, fmt.Errorf("game already finished with status %s", g.status)
	}
	if player != 1 && player != 2 {
		return g.status, fmt.Errorf("invalid player %d: must be 1 or 2", player)
	}
	if row < 0 || row >= g.boardSize || col < 0 || col >= g.boardSize {
		return g.status, fmt.Errorf("position (%d, %d) out of bounds for size %d", row, col, g.boardSize)
	}
	if g.occupancy[row][col] != 0 {
		return g.status, fmt.Errorf("cell (%d, %d) is already occupied by player %d", row, col, g.occupancy[row][col])
	}

	// [Board Occupancy Update]
	g.occupancy[row][col] = player
	g.moveCount++

	delta := 1
	if player == 2 {
		delta = -1
	}

	// [O(1) Line Counting]
	if g.counters.RecordMove(row, col, delta) {
		if player == 1 {
			g.status = Player1Won
		} else {
			g.status = Player2Won
		}
		return g.status, nil
	}

	// [Draw Detection]
	if g.moveCount == g.boardSize*g.boardSize {
		g.status = Draw
	}
	return g.status, nil
}
