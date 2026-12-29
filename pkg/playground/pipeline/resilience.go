package pipeline

import (
	"context"
	"errors"
	"fmt"
	"time"

	"github.com/synoptiq/go-fluxus"
	"golang.org/x/time/rate"
)

var errUnavailable = errors.New("service unavailable")

// ExampleRetryFlaky 任務 7: Retry 搭配 exponential backoff, 前兩次失敗, 第三次成功
func ExampleRetryFlaky() {
	attempts := 0
	flaky := fluxus.StageFunc[string, string](func(_ context.Context, id string) (string, error) {
		attempts++
		if attempts < 3 {
			return "", errUnavailable
		}
		return fmt.Sprintf("%s fetched on attempt %d", id, attempts), nil
	})

	result, err := fluxus.NewRetry[string, string](flaky, 5).
		WithBackoff(func(attempt int) int { return 10 << attempt }). // 毫秒
		Process(context.Background(), "order-1")
	report("7. Retry / flaky fetch", result, err)
}

// ExampleSlowQuery 任務 8: Timeout 中止過慢的 stage; stage 必須自行監聽 ctx.Done()
func ExampleSlowQuery() {
	slow := fluxus.StageFunc[string, string](func(ctx context.Context, _ string) (string, error) {
		select {
		case <-time.After(time.Second):
			return "done", nil
		case <-ctx.Done():
			return "", ctx.Err()
		}
	})

	_, err := fluxus.NewTimeout[string, string](slow, 20*time.Millisecond).
		Process(context.Background(), "SELECT 1")
	report("8. Timeout / slow query", errors.Is(err, context.DeadlineExceeded), err)
}

// ExampleThrottledSend 任務 9: RateLimiter 每 20ms 放行一筆, burst 1, 3 筆至少約 40ms
func ExampleThrottledSend() {
	send := fluxus.StageFunc[int, int](func(_ context.Context, id int) (int, error) {
		return id, nil
	})
	limited := fluxus.NewRateLimiter(send, rate.Every(20*time.Millisecond), 1)

	start := time.Now()
	sent, err := fluxus.NewMap[int, int](limited).Process(context.Background(), []int{1, 2, 3})
	elapsed := time.Since(start).Round(time.Millisecond)
	report("9. RateLimiter / throttled send", fmt.Sprintf("sent %v in %v", sent, elapsed), err)
}

// ExampleCircuitRecovery 任務 10: CircuitBreaker 連續失敗 2 次後開路, 冷卻後以一次成功請求恢復
func ExampleCircuitRecovery() {
	const RESET_TIMEOUT = 30 * time.Millisecond

	healthy := false
	service := fluxus.StageFunc[string, string](func(_ context.Context, _ string) (string, error) {
		if !healthy {
			return "", errUnavailable
		}
		return "pong", nil
	})
	breaker := fluxus.NewCircuitBreaker(service, 2, RESET_TIMEOUT)

	for i := 1; i <= 3; i++ { // 第 3 次直接被擋下, 不會呼叫 service
		result, err := breaker.Process(context.Background(), "ping")
		report(fmt.Sprintf("10. CircuitBreaker / call %d", i), result, err)
	}

	healthy = true
	time.Sleep(2 * RESET_TIMEOUT)
	result, err := breaker.Process(context.Background(), "ping")
	report("10. CircuitBreaker / after cooldown", result, err)
}
