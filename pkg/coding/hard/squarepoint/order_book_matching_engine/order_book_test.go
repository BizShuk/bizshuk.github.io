package main

import "testing"

func TestOrderBookCrossAndBBO(t *testing.T) {
	ob := NewOrderBook()
	if trades := ob.AddOrder(1, Buy, 50, 100); len(trades) != 0 {
		t.Fatalf("expected no trades, got %+v", trades)
	}

	trades := ob.AddOrder(2, Sell, 49, 40)
	if len(trades) != 1 || trades[0].Price != 50 || trades[0].Qty != 40 || trades[0].MakerID != 1 {
		t.Fatalf("unexpected trade: %+v", trades)
	}

	ob.AddOrder(3, Sell, 52, 25)
	bid, hasBid, ask, hasAsk := ob.GetBBO()
	if !hasBid || bid != 50 || !hasAsk || ask != 52 {
		t.Fatalf("unexpected BBO: bid=%d(%v) ask=%d(%v)", bid, hasBid, ask, hasAsk)
	}

	if !ob.CancelOrder(3) {
		t.Fatalf("expected cancel of order 3 to succeed")
	}
	if ob.CancelOrder(3) {
		t.Fatalf("expected second cancel of order 3 to return false")
	}
	bid, hasBid, ask, hasAsk = ob.GetBBO()
	if !hasBid || bid != 50 || hasAsk {
		t.Fatalf("unexpected BBO after cancel: bid=%d(%v) ask=%d(%v)", bid, hasBid, ask, hasAsk)
	}
}

func TestOrderBookPriceTimePriorityFIFO(t *testing.T) {
	ob := NewOrderBook()
	ob.AddOrder(10, Buy, 100, 30)
	ob.AddOrder(20, Buy, 100, 50)
	ob.AddOrder(30, Buy, 101, 20)

	// Incoming sell sweeps best price (101) first, then FIFO at 100 (order 10 before 20).
	trades := ob.AddOrder(40, Sell, 100, 60)
	if len(trades) != 3 {
		t.Fatalf("expected 3 fills, got %+v", trades)
	}
	want := []Trade{
		{MakerID: 30, TakerID: 40, Price: 101, Qty: 20},
		{MakerID: 10, TakerID: 40, Price: 100, Qty: 30},
		{MakerID: 20, TakerID: 40, Price: 100, Qty: 10},
	}
	for i := range want {
		if trades[i] != want[i] {
			t.Fatalf("trade[%d] = %+v, want %+v", i, trades[i], want[i])
		}
	}
}

func TestOrderBookCancelBeforeMatch(t *testing.T) {
	ob := NewOrderBook()
	ob.AddOrder(1, Sell, 100, 50)
	ob.AddOrder(2, Sell, 101, 50)
	ob.CancelOrder(1)

	trades := ob.AddOrder(3, Buy, 105, 25)
	if len(trades) != 1 || trades[0].MakerID != 2 || trades[0].Price != 101 || trades[0].Qty != 25 {
		t.Fatalf("cancelled order should be skipped, got %+v", trades)
	}
}
