package quest

import "fmt"

type ServerProcess struct {
	serverCount     int
	requests        []int
	serverFrequency []int
}

// NewServerProcess 建立排程問題實例；serverCount 為負數或任一請求指向不存在的伺服器時回傳 error。
func NewServerProcess(serverCount int, requests []int) (ServerProcess, error) {
	if serverCount < 0 {
		return ServerProcess{}, fmt.Errorf("serverCount must be non-negative, got %d", serverCount)
	}

	frequency := make([]int, serverCount)
	for index, serverID := range requests {
		if serverID < 0 || serverID >= serverCount {
			return ServerProcess{}, fmt.Errorf("requests[%d]=%d out of range [0, %d)", index, serverID, serverCount)
		}
		frequency[serverID]++
	}

	return ServerProcess{serverCount: serverCount, requests: requests, serverFrequency: frequency}, nil
}
