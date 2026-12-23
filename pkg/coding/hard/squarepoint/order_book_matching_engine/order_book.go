package main

import "container/heap"

// OrderBook [Dual Heaps + Lazy Deletion + Price-Time Priority] implements a
// single-symbol limit order matching engine.
//
// Time:
//   - AddOrder: O(log n) amortized per resting order / fill
//   - CancelOrder: O(1) via hash map lookup + lazy deletion
//   - GetBBO: O(1) amortized (prunes dead orders only when they reach the top)
//
// Space: O(n) active orders (plus cancelled orders until popped from heap top).
type OrderBook struct {
	bids   orderHeap
	asks   orderHeap
	orders map[int]*Order
	seq    uint64
}

// NewOrderBook constructs an empty OrderBook.
func NewOrderBook() *OrderBook {
	return &OrderBook{
		bids:   orderHeap{isBid: true},
		asks:   orderHeap{isBid: false},
		orders: make(map[int]*Order),
	}
}

// cleanTop [Dead-Order Pruning] pops cancelled or zero-quantity orders from heap top.
func (ob *OrderBook) cleanTop(h *orderHeap) {
	for h.Len() > 0 {
		top := h.items[0]
		if !top.Cancelled && top.Qty > 0 {
			return
		}
		heap.Pop(h)
	}
}

// AddOrder [Cross-Side Matching & Resting] matches an incoming limit order against
// the opposite side using price-time priority and rests any unfilled quantity.
func (ob *OrderBook) AddOrder(id int, side Side, price, qty int) []Trade {
	if qty <= 0 {
		return nil
	}
	var trades []Trade
	remaining := qty

	// [Cross-Side Matching]
	if side == Buy {
		for remaining > 0 {
			ob.cleanTop(&ob.asks)
			if ob.asks.Len() == 0 || ob.asks.items[0].Price > price {
				break
			}
			maker := ob.asks.items[0]
			fill := min(remaining, maker.Qty)
			maker.Qty -= fill
			remaining -= fill
			trades = append(trades, Trade{
				MakerID: maker.ID,
				TakerID: id,
				Price:   maker.Price, // resting maker price
				Qty:     fill,
			})
			if maker.Qty == 0 {
				delete(ob.orders, maker.ID)
				heap.Pop(&ob.asks)
			}
		}
	} else {
		for remaining > 0 {
			ob.cleanTop(&ob.bids)
			if ob.bids.Len() == 0 || ob.bids.items[0].Price < price {
				break
			}
			maker := ob.bids.items[0]
			fill := min(remaining, maker.Qty)
			maker.Qty -= fill
			remaining -= fill
			trades = append(trades, Trade{
				MakerID: maker.ID,
				TakerID: id,
				Price:   maker.Price, // resting maker price
				Qty:     fill,
			})
			if maker.Qty == 0 {
				delete(ob.orders, maker.ID)
				heap.Pop(&ob.bids)
			}
		}
	}

	// [Rest Unfilled Remainder]
	if remaining > 0 {
		ob.seq++
		order := &Order{
			ID:    id,
			Side:  side,
			Price: price,
			Qty:   remaining,
			Seq:   ob.seq,
		}
		ob.orders[id] = order
		if side == Buy {
			heap.Push(&ob.bids, order)
		} else {
			heap.Push(&ob.asks, order)
		}
	}
	return trades
}

// CancelOrder [Lazy Cancellation] cancels a resting order in O(1) via lazy deletion.
// Returns false if the order is unknown or already filled/cancelled.
func (ob *OrderBook) CancelOrder(id int) bool {
	order, ok := ob.orders[id]
	if !ok {
		return false
	}
	order.Cancelled = true
	delete(ob.orders, id)
	return true
}

// GetBBO [Live Top-of-Book Query] returns the Best Bid and Offer prices after
// pruning dead orders on top.
func (ob *OrderBook) GetBBO() (bestBid int, hasBid bool, bestAsk int, hasAsk bool) {
	ob.cleanTop(&ob.bids)
	ob.cleanTop(&ob.asks)
	if ob.bids.Len() > 0 {
		bestBid, hasBid = ob.bids.items[0].Price, true
	}
	if ob.asks.Len() > 0 {
		bestAsk, hasAsk = ob.asks.items[0].Price, true
	}
	return
}
