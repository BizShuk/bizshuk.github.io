package graph

// priorityQueueItem wraps a vertex and its current accumulated distance for the priority queue.
type priorityQueueItem[V comparable, W NumericWeight] struct {
	vertex   V
	distance W
}

type dijkstraPriorityQueue[V comparable, W NumericWeight] []priorityQueueItem[V, W]

func (queue dijkstraPriorityQueue[V, W]) Len() int {
	return len(queue)
}

func (queue dijkstraPriorityQueue[V, W]) Less(indexA, indexB int) bool {
	return queue[indexA].distance < queue[indexB].distance
}

func (queue dijkstraPriorityQueue[V, W]) Swap(indexA, indexB int) {
	queue[indexA], queue[indexB] = queue[indexB], queue[indexA]
}

func (queue *dijkstraPriorityQueue[V, W]) Push(element any) {
	*queue = append(*queue, element.(priorityQueueItem[V, W]))
}

func (queue *dijkstraPriorityQueue[V, W]) Pop() any {
	oldSlice := *queue
	count := len(oldSlice)
	lastItem := oldSlice[count-1]
	*queue = oldSlice[0 : count-1]
	return lastItem
}
