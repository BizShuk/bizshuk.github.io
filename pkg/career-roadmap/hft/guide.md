# 量化交易與高可用交易系統架構實戰指南

本指南整合 **超低延遲核心交易系統（Track A）** 與 **高可用分散式資金交易系統（Track B）** 的架構設計原則、**Java vs. Golang** 底層實作對照，以及 Staff 級別系統設計與結合 [Resume.md](../../resume/Resume.md) 過去經驗的深挖（Grill-Me）實戰題庫。

> 配合閱讀：[HFT 職涯路線圖與 JD 目標矩陣 (README.md)](README.md) · [互動版頁面 (index.html)](index.html)

---

## 目錄

1. [架構分層總覽：Track A 與 Track B 適用場景](#1-架構分層總覽track-a-與-track-b-適用場景)
2. [Track A：超低延遲交易系統與底層架構](#2-track-a超低延遲交易系統與底層架構)
   - [2.1 Java vs. Golang 量化交易底層效能對比](#21-java-vs-golang-量化交易底層效能對比)
   - [2.2 Zero-GC 記憶體管理、指標追逐與 Cacheline 對齊](#22-zero-gc-記憶體管理指標追逐與-cacheline-對齊)
   - [2.3 無鎖 SPSC Ring Buffer 實作對照（Java vs. Go）](#23-無鎖-spsc-ring-buffer-實作對照java-vs-go)
   - [2.4 核心撮合引擎（Matching Engine）與 L2/L3 Order Book](#24-核心撮合引擎matching-engine與-l2l3-order-book)
   - [2.5 行情處理系統（Market Data Feed Handler）與非阻塞 Gap Fill](#25-行情處理系統market-data-feed-handler與非阻塞-gap-fill)
   - [2.6 智能訂單路由器（Smart Order Router, SOR）與策略緩衝](#26-智能訂單路由器smart-order-router-sor與策略緩衝)
   - [2.7 金融通訊協定（FIX Protocol vs. SBE / OUCH / ITCH）](#27-金融通訊協定fix-protocol-vs-sbe--ouch--itch)
   - [2.8 Linux 核心、網路與硬體加速調優](#28-linux-核心網路與硬體加速調優)
3. [Track B：高可用分散式交易與 OKX P2P 隔離架構](#3-track-b高可用分散式交易與-okx-p2p-隔離架構)
   - [3.1 多區域高可用（Multi-Region HA）與三方自動化對帳](#31-多區域高可用multi-region-ha與三方自動化對帳)
   - [3.2 階段性狀態機、重試邊界與全鏈路冪等性（Java vs. Go）](#32-階段性狀態機重試邊界與全鏈路冪等性java-vs-go)
   - [3.3 幣種與區域化隔離架構（OKX P2P 實戰場景）](#33-幣種與區域化隔離架構okx-p2p-實戰場景)
4. [核心架構面試題庫與決策框架（Q1 – Q12）](#4-核心架構面試題庫與決策框架q1--q12)
5. [過去經驗「Grill-Me」自我深挖實戰題庫（含 Resume 錨點）](#5-過去經驗grill-me自我深挖實戰題庫含-resume-錨點)

---

## 1. 架構分層總覽：Track A 與 Track B 適用場景

現代金融與加密貨幣交易基礎設施依**延遲預算（Latency Budget）**與**一致性模型**嚴格劃分為兩大技術路線：

| 評估維度 | Track A：超低延遲核心交易系統 | Track B：高可用分散式業務與清算系統 |
| :--- | :--- | :--- |
| **適用機構與團隊** | 量化對沖基金、HFT 做市商、交易所核心撮合引擎與行情部門 | 大型交易所業務線（如 OKX P2P Trading / Trading Services）、支付清算平台、錢包帳務核心 |
| **延遲目標 ($p99.9$)** | 亞微秒至數十微秒（`100 ns – 50 µs`），追求極致確定性尾延遲 | 毫秒至百毫秒級（`5 ms – 200 ms`），追求高吞吐與水平擴展 |
| **核心技術棧** | Modern C++20、Zero-GC Java（Off-Heap、Disruptor、Agrona）、Rust、FPGA | Java 8+/Spring Boot/Spring Cloud、Golang (`Kitex/gRPC`)、Kafka/RocketMQ、Redis、MySQL/PostgreSQL、ES |
| **資料儲存與狀態** | 記憶體內駐留狀態（In-Memory State）+ 循序日誌複製（Sequenced Journal） | 關聯式資料庫 ACID + 分散式最終一致性（Transactional Outbox / TCC） |
| **首要工程瓶頸** | CPU Cache 命中率、False Sharing、Lock-free 佇列、Linux 網路協定棧開銷 | 跨服務資金安全、熱點帳戶行鎖競爭、狀態機併發競態與多地區故障隔離 |
| **與履歷的距離** | 中長期橋接（Phase 2–3；先從 Quant Platform / SRE / Java 開發切入） | 立即可投核心主戰場（ByteDance 錢包 `5M QPS` + 跨 DC 容錯 + 對帳直接映射） |

---

## 2. Track A：超低延遲交易系統與底層架構

### 2.1 Java vs. Golang 量化交易底層效能對比

在 `10 µs – 5 ms` 的交易執行器、OMS 與行情基礎設施中，Java 與 Go 因執行期設計哲學不同，呈現高度互補的效能特性：

| 評估維度 | Java（Zero-GC / Low-Latency 模式） | Golang（Go） | 量化交易實戰影響 |
| :--- | :--- | :--- | :--- |
| **峰值計算吞吐量**<br>(JIT vs. AOT) | **極高（穩態後領先 20%–40%）**<br>HotSpot C2 JIT 具備執行期 PGO、投機內聯與自動 SIMD 向量化。 | **中等**<br>AOT 靜態編譯追求編譯速度，缺乏自動 SIMD 向量化（需手寫 Plan9 Assembly）。 | 涉及複雜期權定價模型或大量即時技術指標運算時，預熱後的 Java 算力更強。 |
| **記憶體佈局與**<br>**Value Types** | **原生較弱（需繞道 Off-heap）**<br>標準物件帶有 12-byte Object Header，易引發 Pointer Chasing；需依賴 Agrona / FFM API。 | **原生強大**<br>支援純值型別 `struct` 與連續記憶體切片（`[]Order`），無物件標頭，CPU Cache 局部性極佳。 | Go 更容易寫出低 GC 壓力、對 CPU Cache 友好的扁平資料結構，工程門檻較低。 |
| **GC 機制與**<br>**尾延遲 ($p99.9$)** | **可完全關閉（Epsilon GC）**<br>配合 Off-Heap 預分配，可實現盤中 **0 次 GC** 與零停頓。 | **極低停頓，但無法徹底消除背景掃描**<br>STW < 500 µs，但 GC Write Barrier 與背景標記仍會干擾快取。 | 對 $p99.99 < 50\ \mu\text{s}$ 系統，Zero-GC Java 確定性更高；毫秒級系統 Go 開箱即用更穩。 |
| **執行緒排程與**<br>**CPU 綁核** | **1:1 OS Thread（精準可控）**<br>可透過 JNI 鎖定隔離物理核心（`isolcpus`）執行 Busy-Spin。 | **M:N GMP 協程排程器**<br>Work Stealing 與非同步搶佔（`SIGURG`）會干擾 CPU 親和性。 | 單核確定性迴圈 Java 更易鎖死硬體；高併發多交易所 WebSocket 連線則 Go 完勝。 |
| **Kernel Bypass 與**<br>**FFI 呼叫開銷** | **極低（~10–20 ns）**<br>透過 Panama FFM API 或 JNI 呼叫 Solarflare `ef_vi` / DPDK 效率極高。 | **較高（~40–100 ns）**<br>`cgo` 呼叫需切換 Goroutine 動態堆疊並通知排程器，高頻呼叫會成瓶頸。 | 接入網卡硬體加速（Solarflare OpenOnload / RDMA）時，Java 整合效率優於 Go。 |
| **冷啟動與預熱** | **慢（需數分鐘 Warmup）**<br>開盤前須灌入模擬行情觸發 C2 編譯，防範盤中逆優化（Deoptimization）。 | **極快（毫秒級啟動即滿血）**<br>原生二進位檔啟動即達 100% 效能，無預熱與逆優化抖動。 | 需要頻繁重啟與快速部署的 24/7 Crypto 市場，Go 運維穩定性極高。 |

---

### 2.2 Zero-GC 記憶體管理、指標追逐與 Cacheline 對齊

| 比較維度 | Java（Zero-GC / Off-Heap 模式） | Golang（Data-Oriented / `noscan` 模式） |
| :--- | :--- | :--- |
| **1. Zero-GC 與記憶體配置** | 透過 `ByteBuffer.allocateDirect` 繞過 JVM Heap，搭配 **Epsilon GC** 關閉垃圾回收。 | 使用無指標 `struct` 連續切片（`noscan` Span），搭配 `SetGCPercent(-1)` 延後觸發。 |
| **2. 消除 Pointer Chasing** | 原始型別開放定址雜湊表（Agrona）+ Off-Heap 固定步長 Slab 偏移量讀寫。 | Structure of Arrays（SoA）平行一維切片 + `uint32` 整數索引句柄。 |
| **3. 64-Byte Cacheline 對齊** | 透過父類別欄位填充、`@Contended` 或 Panama FFM 指定 64B 邊界對齊。 | 結構體內顯式宣告 `[56]byte` 填充，並用編譯期陣列長度斷言鎖死大小。 |
| **4. 效能與佈局驗證** | JMH `-prof gc` 驗證 `0 B/op`，JOL 工具檢查物件實體記憶體偏移。 | `go build -gcflags="-m=2"` 檢查逃逸分析，`go test -benchmem` 驗證 `0 allocs/op`。 |

#### 核心機制程式碼對照

**1. Zero-GC 記憶體配置**

```java
// Java: 申請 JVM Heap 之外的原生記憶體（GC 完全不會掃描此區域）
UnsafeBuffer buf = new UnsafeBuffer(ByteBuffer.allocateDirect(1 << 20));
buf.putLong(offset, price); // Hot Path 零物件配置 (0 Bytes Allocated)
// JVM Flags: -XX:+UnlockExperimentalVMOptions -XX:+UseEpsilonGC -XX:+AlwaysPreTouch -XX:+UseLargePages
```

```go
// Go: 結構體內部零指標 -> Runtime 標記為 noscan，GC 完全跳過掃描
type Order struct {
	ID, Price, Qty int64 // 24 Bytes，無任何指標欄位 (*T, string, slice, map)
}
pool := make([]Order, 1<<20) // 單一連續記憶體區塊預分配
// Runtime 調優: debug.SetGCPercent(-1); debug.SetMemoryLimit(math.MaxInt64)
```

**2. 消除指標追逐（Pointer Chasing）**

```java
// Java: 改用 Agrona 原始型別雜湊表 + 固定步長 (64 Bytes) 的 Off-Heap Slab
Long2LongHashMap idToSlot = new Long2LongHashMap(1024, 0.5f, -1L);
int slot = (int) idToSlot.get(orderId);
long qty = slabBuf.getLong(slot * 64 + QTY_OFFSET);
```

```go
// Go: 改用平行一維切片 (SoA) + 整數索引取代記憶體指標
type OrderBook struct {
	Prices []int64
	Qtys   []int64
	Next   []uint32 // 使用陣列索引取代 *Order 指標
}
qty := book.Qtys[slotIdx] // 連續記憶體循序讀取，最大化 CPU 硬體預取效率
```

**3. 64-Byte Cacheline 對齊（避免 False Sharing）**

```java
// Java: JVM 會重排單一類別欄位順序，必須透過繼承或 @Contended 強制隔離
abstract class PadLeft { long p1, p2, p3, p4, p5, p6, p7; }
final class PaddedCursor extends PadLeft {
	volatile long seq; // 獨佔完整 64-Byte Cache Line
}
```

```go
// Go: 編譯器嚴格保留宣告順序，直接填入 56 Bytes 補齊 64 Bytes
type PaddedCursor struct {
	Seq atomic.Uint64 // 8 Bytes
	_   [56]byte      // 56 Bytes 填充，防止多核心讀寫相鄰變數引發 False Sharing
}
var _ [64 - unsafe.Sizeof(PaddedCursor{})]byte // 編譯期大小斷言
```

---

### 2.3 無鎖 SPSC Ring Buffer 實作對照（Java vs. Go）

設計四大核心：**$2^N$ 容量位元遮罩（`seq & mask`）**、**64-byte Cache Line 隔離**、**本地快取對手游標（減少 MESI 匯流排流量）**，以及 **Acquire / Release 記憶體屏障語意**。

#### Java 實作（`VarHandle` + 繼承填充 + Off-Heap）

```java
import java.lang.invoke.MethodHandles;
import java.lang.invoke.VarHandle;
import java.nio.ByteBuffer;

abstract class Pad0 { long p1, p2, p3, p4, p5, p6, p7; }
abstract class ProducerFields extends Pad0 {
    long prodIdx;
    long cachedConsIdx; // 生產者本地快取的消費者游標
}
abstract class Pad1 extends ProducerFields { long p11, p12, p13, p14, p15, p16, p17; }
abstract class ConsumerFields extends Pad1 {
    long consIdx;
    long cachedProdIdx; // 消費者本地快取的生產者游標
}
abstract class Pad2 extends ConsumerFields { long p21, p22, p23, p24, p25, p26, p27; }

public final class OffHeapSpscRingBuffer extends Pad2 {
    private static final VarHandle PROD_IDX_VH;
    private static final VarHandle CONS_IDX_VH;
    private static final int STRIDE = 64;

    static {
        try {
            MethodHandles.Lookup l = MethodHandles.lookup();
            PROD_IDX_VH = l.findVarHandle(ProducerFields.class, "prodIdx", long.class);
            CONS_IDX_VH = l.findVarHandle(ConsumerFields.class, "consIdx", long.class);
        } catch (ReflectiveOperationException e) {
            throw new ExceptionInInitializerError(e);
        }
    }

    private final int mask;
    private final ByteBuffer buffer;

    public OffHeapSpscRingBuffer(int capacityPowerOfTwo) {
        if (Integer.bitCount(capacityPowerOfTwo) != 1) {
            throw new IllegalArgumentException("Capacity must be a power of 2");
        }
        this.mask = capacityPowerOfTwo - 1;
        this.buffer = ByteBuffer.allocateDirect(capacityPowerOfTwo * STRIDE);
    }

    public boolean offer(long orderId, long price, long qty) {
        final long currentProd = this.prodIdx;
        final long wrapPoint = currentProd - (this.mask + 1);

        if (this.cachedConsIdx <= wrapPoint) {
            this.cachedConsIdx = (long) CONS_IDX_VH.getAcquire(this);
            if (this.cachedConsIdx <= wrapPoint) {
                return false;
            }
        }

        final int offset = ((int) currentProd & this.mask) * STRIDE;
        buffer.putLong(offset, orderId);
        buffer.putLong(offset + 8, price);
        buffer.putLong(offset + 16, qty);

        PROD_IDX_VH.setRelease(this, currentProd + 1);
        return true;
    }

    public boolean poll(OrderEvent outEvent) {
        final long currentCons = this.consIdx;

        if (this.cachedProdIdx <= currentCons) {
            this.cachedProdIdx = (long) PROD_IDX_VH.getAcquire(this);
            if (this.cachedProdIdx <= currentCons) {
                return false;
            }
        }

        final int offset = ((int) currentCons & this.mask) * STRIDE;
        outEvent.orderId = buffer.getLong(offset);
        outEvent.price = buffer.getLong(offset + 8);
        outEvent.qty = buffer.getLong(offset + 16);

        CONS_IDX_VH.setRelease(this, currentCons + 1);
        return true;
    }

    public static final class OrderEvent {
        public long orderId, price, qty;
    }
}
```

#### Golang 實作（`atomic.Uint64` + 顯式 `[N]byte` 填充 + 無指標值切片）

```go
package ringbuffer

import (
	"sync/atomic"
	"unsafe"
)

type OrderEvent struct {
	OrderID int64
	Price   int64
	Qty     int64
	_       [40]byte // 24 + 40 = 64 Bytes
}

var _ [64 - unsafe.Sizeof(OrderEvent{})]byte

type SpscRingBuffer struct {
	_             [64]byte
	prodIdx       atomic.Uint64
	cachedConsIdx uint64
	_             [48]byte
	consIdx       atomic.Uint64
	cachedProdIdx uint64
	_             [48]byte
	mask          uint64
	buf           []OrderEvent
	_             [32]byte
}

func NewSpscRingBuffer(capacityPowerOfTwo uint64) *SpscRingBuffer {
	if capacityPowerOfTwo == 0 || (capacityPowerOfTwo&(capacityPowerOfTwo-1)) != 0 {
		panic("capacity must be a power of 2")
	}
	return &SpscRingBuffer{
		mask: capacityPowerOfTwo - 1,
		buf:  make([]OrderEvent, capacityPowerOfTwo),
	}
}

func (rb *SpscRingBuffer) Offer(orderID, price, qty int64) bool {
	currentProd := rb.prodIdx.Load()
	wrapPoint := currentProd - (rb.mask + 1)

	if rb.cachedConsIdx <= wrapPoint {
		rb.cachedConsIdx = rb.consIdx.Load()
		if rb.cachedConsIdx <= wrapPoint {
			return false
		}
	}

	slot := &rb.buf[currentProd&rb.mask]
	slot.OrderID = orderID
	slot.Price = price
	slot.Qty = qty

	rb.prodIdx.Store(currentProd + 1)
	return true
}

func (rb *SpscRingBuffer) Poll(out *OrderEvent) bool {
	currentCons := rb.consIdx.Load()

	if rb.cachedProdIdx <= currentCons {
		rb.cachedProdIdx = rb.prodIdx.Load()
		if rb.cachedProdIdx <= currentCons {
			return false
		}
	}

	*out = rb.buf[currentCons&rb.mask]
	rb.consIdx.Store(currentCons + 1)
	return true
}
```

---

### 2.4 核心撮合引擎（Matching Engine）與 L2/L3 Order Book

* **單執行緒確定性狀態機（Single-Writer Event Loop）：**
  * 所有入站指令先經由 **Sequencer** 賦予單調遞增全域序號並寫入順序日誌（Journal），再交由綁定單一隔離 CPU 核心的撮合迴圈循序執行。
  * **高可用熱備援（Primary-Backup Replication）：** 備援節點透過 Aeron Cluster / Chronicle Queue 即時接收相同的 Sequenced Journal 事件流並在記憶體中重演確定性狀態機，主節點故障時可在毫秒內無縫接管，無需冷啟動查詢資料庫。
* **L2 / L3 Limit Order Book 資料結構：**
  * **`OrderMap`（開放定址原始型別雜湊表）：** 儲存 `order_id -> slab_slot_index`，實現 $O(1)$ 定位訂單。
  * **`PriceLevel`（價格檔位索引）：** 維護最優買賣價（Best Bid / Best Ask）指標與該價位累積總量（L2 視圖）。
  * **侵入式雙向鏈結串列（Intrusive Doubly-Linked List）：** 在預分配的 Off-Heap Slab 槽位內嵌入 `int prev_slot_idx` 與 `int next_slot_idx`（取代物件指標），將同價格檔位的訂單按到達時間串接，同時滿足 **Price-Time Priority 撮合**與 **$O(1)$ 任意位置撤單**。

---

### 2.5 行情處理系統（Market Data Feed Handler）與非阻塞 Gap Fill

處理交易所 **Multicast UDP** 行情時，接收迴圈絕不可阻塞，否則會導致 Kernel Socket Buffer（`SO_RCVBUF`）溢位引發連鎖丟包：

1. **第一層（A/B 雙路多播仲裁）：** 同時監聽交易所實體隔離的 Line A 與 Line B 多播流，先到先處理，後到相同 `MsgSeqNum` 直接丟棄。
2. **第二層（非阻塞環形亂序暫存區 Circular Stash）：** 遇到超前封包（`pkt.seq > expected_seq`）時，直接透過位元遮罩 `slot = pkt.seq & mask` 零拷貝存入預分配環形緩衝區，同時將該標的的本地 Order Book 狀態標記為 **`STALE`**（風控層禁止策略依據殘缺盤口激進吃單），並啟動微計時器（`50 µs – 300 µs`）過濾純網路亂序。
3. **第三層（異步 TCP 補傳）：** 微計時器逾時後，透過無鎖 SPSC Queue 通知獨立的 Recovery Worker 執行緒，經由預建的 TCP Replay 長連線向交易所請求補傳；補齊後立即連續排空（Drain）Stash 中的後續封包並恢復 `VALID` 狀態。
4. **第四層（全量 Snapshot 降級同步）：** 若丟包跨度超出 Replay 視窗或 Stash 即將溢位，Recovery Worker 拉取帶有基準序號 $S$ 的全量訂單簿快照，丟棄 Stash 中所有 $\le S$ 的舊增量，載入快照後重播 $> S$ 的暫存增量追平即時流。

---

### 2.6 智能訂單路由器（Smart Order Router, SOR）與策略緩衝

* **聚合訂單簿（Consolidated Order Book）與全包成本計算：**
  $$\text{Effective Price} = \text{Displayed Price} \pm \text{Taker/Maker Fee} + \text{Expected Slippage} + \text{Latency Risk Penalty}$$
* **SOR 核心防護機制：**
  * **Overfill Protection（過度成交防護）：** 嚴格維護 `In-Flight Qty`（在途未決子單數量），確保 $\text{Filled} + \text{In-Flight} \le \text{Parent Target}$。
  * **Latency Equalization（延遲對齊發單）：** 針對不同交易所的網路 RTT 差異執行交錯發單（Staggered Release），讓多筆子單在同一微秒抵達各所撮合引擎，防止 HFT 捕食者偵測掃盤訊號並抽單（Quote Fading）。
  * **跨所幽靈流動性折扣：** 針對同一家大型做市商同時在多所掛出的重複深度，依據歷史相關性矩陣進行權重折減。
* **策略層「價格緩衝」映射：**
  * **Marketable Limit Collar：** 激進吃單時改用「最優價 $\pm \Delta$ Ticks 的 IOC 限價單」，防止閃崩滑點失控。
  * **No-Trade Zone（遲滯緩衝帶）：** 做市商在公允價值附近設定 $\pm \delta$ 緩衝區間，未突破邊界前不頻繁改單，保留訂單簿中的時間優先排隊位置（Queue Priority）。
  * **Adverse Selection Skew：** 偵測到毒流（Toxic Order Flow）時動態擴大買賣價差或偏移報價，防止成為過期報價（Stale Quote）。

---

### 2.7 金融通訊協定（FIX Protocol vs. SBE / OUCH / ITCH）

* **FIX Protocol（4.2 / 4.4 / 5.0）：**
  * 採用 `Tag=Value` 字串格式並以 SOH（`0x01`）分隔，包含 Header（`8=BeginString`、`9=BodyLength`、`35=MsgType`、`34=MsgSeqNum`）、Body 與 Trailer（`10=CheckSum`）。
  * **Session Layer：** 透過雙向獨立序號、`Heartbeat (35=0)`、`ResendRequest (35=2)` 與 `SequenceReset-GapFill (35=4)` 保證訊息不漏。
  * **Application Layer：** 訂單回報（`ExecutionReport, 35=8`）同時攜帶單次事件類型 `150=ExecType` 與訂單累積狀態 `39=OrdStatus`；改單（`35=G`）必須產生新 `11=ClOrdID` 並透過 `41=OrigClOrdID` 關聯原單。
* **低延遲二進位協定（SBE / OUCH / ITCH）：**
  * 移除 ASCII 標籤與分隔符掃描，採用固定偏移量與記憶體對齊佈局，CPU 解碼耗時從標準 FIX 的 `1–5 µs` 壓縮至 **`20–50 ns`**。

---

### 2.8 Linux 核心、網路與硬體加速調優

| 調優項目 | 消除的延遲抖動來源 | 核心配置指令 / 參數 |
| :--- | :--- | :--- |
| **1. CPU 核心綁定** | OS 排程器 Context Switch、Timer Tick 中斷、RCU 回呼 | GRUB: `isolcpus=managed_irq,domain,2-7 nohz_full=2-7 rcu_nocbs=2-7`<br>啟動: `taskset -c 2 chrt -f 99 ./engine` |
| **2. NUMA 親和性** | 跨 CPU Socket 互連匯流排（UPI / Infinity Fabric）存取與遠端 PCIe DMA | 查詢網卡節點: `cat /sys/class/net/<nic>/device/numa_node`<br>綁定: `numactl --physcpubind=2 --membind=0 ./engine` |
| **3. 關閉 HT 與 C-states** | 邏輯核心爭搶 L1/L2 Cache、CPU 從深度休眠喚醒延遲（50–150 µs） | GRUB: `intel_idle.max_cstate=0 intel_pstate=disable`<br>執行期: `echo off > /sys/devices/system/cpu/smt/control` |
| **4. 靜態 HugePages** | CPU TLB Miss 觸發多級 Page Table Walk 與 `khugepaged` 記憶體整理停頓 | GRUB: `default_hugepagesz=1G hugepagesz=1G hugepages=16 transparent_hugepage=never` |
| **5. 網卡中斷合併與 Kernel Bypass** | 網卡批次累積封包等待時間與 Linux Kernel TCP/IP 協定棧拷貝開銷 | `ethtool -C <nic> adaptive-rx off rx-usecs 0` 並綁定 IRQ；進階採用 **Solarflare OpenOnload / `ef_vi`**、**RDMA (RoCEv2)** 或 **DPDK**。 |
| **6. FPGA / ASIC 協作** | 軟體層封包解析與風控額度檢查延遲 | 透過 PCIe BAR 與 DMA Ring Buffer 將風控硬限制與行情解碼卸載至 FPGA。 |

---

## 3. Track B：高可用分散式交易與 OKX P2P 隔離架構

### 3.1 多區域高可用（Multi-Region HA）與三方自動化對帳

* **跨區域寫入拓撲：**
  * 避免跨洲際分散式鎖（跨洋 RTT 達 `100–200 ms`）。採用**按業務線或 `fiat_currency` 切分 Home Region 的分片雙活架構**，同城雙活同步複製保證 `RPO = 0`，異地非同步複製實現災難備援。
* **雙層三方自動化對帳：**
  * **T+0 準即時流式對帳：** 訂閱交易事件與帳務流水，分鐘級比對**訂單狀態聚合金額**、**錢包服務凍結餘額總和**與**複式記帳明細**。
  * **T+1 離線全量對帳：** 每日固定切點比對全量帳本與外部法幣／支付通道對帳單。
  * **異常處置原則：** 發現差額（Diff）時優先**自動掛起異常訂單與帳戶出金**並觸發 P0 告警，僅對明確超時且確認未入帳的安全中間態自動補償。

---

### 3.2 階段性狀態機、重試邊界與全鏈路冪等性（Java vs. Go）

將資金鏈路拆分為明確階段（`INIT -> FROZEN -> UNPAID -> PAID -> RELEASING -> RELEASED`）：

* **熱點商家防超賣：** 先以 Redis Lua Script 原子預扣廣告額度擋掉無效流量，資料庫層採用樂觀鎖 CAS 或庫存分桶降低單行鎖競爭。
* **外部通道超時（Unknown State）：** 收到 RPC Read Timeout 時嚴禁直接判定失敗，須將訂單置於中間態（如 `RELEASING`），由補償 Worker 攜帶**相同冪等鍵**執行「非同步回調為主 + 有限次數指數退避主動查詢為輔」。

#### Java 實作（Spring Boot + 狀態機 CAS + Transactional Outbox）

```java
@Service
public class P2POrderService {
    private final OrderRepository orderRepo;
    private final OutboxRepository outboxRepo;

    @Transactional(rollbackFor = Exception.class)
    public void confirmPaymentAndStartRelease(String orderId, long expectedVersion, String idempotencyKey) {
        // 1. 狀態機原子躍遷：利用資料庫行鎖 + 預期前置狀態 + 版本號攔截併發重入
        int updated = orderRepo.compareAndSetStatus(
            orderId,
            OrderStatus.PAID,
            OrderStatus.RELEASING,
            expectedVersion
        );
        if (updated == 0) {
            throw new ConcurrentStateConflictException("Order state already transitioned: " + orderId);
        }

        // 2. 寫入本地訊息表，與訂單狀態更新在同一本地 ACID 交易內提交
        OutboxEvent event = OutboxEvent.builder()
            .idempotencyKey(idempotencyKey) // 資料庫 Unique Index 確保全鏈路冪等
            .aggregateId(orderId)
            .eventType("WALLET_UNFREEZE_AND_TRANSFER")
            .status(OutboxStatus.PENDING)
            .build();
        outboxRepo.insertIgnoreDuplicate(event);
    }
}
```

#### Golang 實作（Redis Lua 原子預扣 + SQL 狀態機 CAS）

```go
const reserveAdLua = `
local avail = tonumber(redis.call('GET', KEYS[1]) or '-1')
local req = tonumber(ARGV[1])
if avail < req then
    return -1
end
return redis.call('DECRBY', KEYS[1], req)
`

func (s *OrderService) TransitionToReleasing(ctx context.Context, tx *sql.Tx, orderID string, expectedVer int64) error {
	res, err := tx.ExecContext(ctx, `
		UPDATE p2p_orders 
		SET status = 'RELEASING', version = version + 1, updated_at = NOW()
		WHERE order_id = ? AND status = 'PAID' AND version = ?`,
		orderID, expectedVer,
	)
	if err != nil {
		return err
	}
	rows, _ := res.RowsAffected()
	if rows == 0 {
		return ErrConcurrentStateConflict
	}

	idemKey := orderID + ":RELEASE"
	_, err = tx.ExecContext(ctx, `
		INSERT INTO outbox_events (idempotency_key, order_id, event_type, status)
		VALUES (?, ?, 'WALLET_RELEASE', 'PENDING')
		ON DUPLICATE KEY UPDATE id = id`,
		idemKey, orderID,
	)
	return err
}
```

---

### 3.3 幣種與區域化隔離架構（OKX P2P 實戰場景）

針對越南盾（VND）、奈及利亞奈拉（NGN）、港幣（HKD）等不同法幣區的支付規則、超時時間與風控策略差異：

1. **策略模式 + 動態配置中心：** 將核心狀態機流轉保留在主服務，把支付校驗、超時計算與風控門檻（如高風險訂單 `T+N` 提現鎖定）抽象為獨立 Strategy 介面，透過動態配置中心（Apollo / Nacos / etcd）下發規則參數與開關熱更新，新增法幣區無需重新部署核心服務。
2. **混合資料隔離策略（Blast Radius Isolation）：**
   * **邏輯隔離（長尾幣種）：** 共用資料庫分片集群與 Redis Cluster，以 `fiat_currency` 作為 Shard Key 與 Cache Key 前綴（`p2p:{fiat}:ad:{id}`）。
   * **物理隔離（頭部高併發幣種如 VND / NGN）：** 配置獨立資料庫實例（Dedicated DB Instance）、獨立 Redis Cluster 與獨立 MQ Consumer Group，防止單一市場流量暴增拖垮全球服務。

---

## 4. 核心架構面試題庫與決策框架（Q1 – Q12）

### Track A：低延遲交易系統題庫（Q1 – Q6）

* **Q1 — Zero-GC 與 Off-Heap 實戰：**
  * LMAX Disruptor 透過預分配 Ring Buffer、Cache-Line Padding 與 Sequence Gating 消除鎖競爭；Agrona 提供原生記憶體 `UnsafeBuffer` 與無裝箱集合（`Long2LongHashMap`）；Chronicle Queue 透過 OS `mmap` 實現低延遲持久化日誌與跨行程通訊。搭配 Off-Heap 與 JIT Escape Analysis（標量替換）確保 Hot Path 零 GC 停頓。
* **Q2 — 撮合引擎狀態機與高可用複製：**
  * 採用 Single-Writer Event Loop 消除鎖與上下文切換，確保狀態機 100% 確定性，僅需透過 Sequencer + Journal Replication 複製輕量級輸入事件即可實現毫秒級主備切換。L3 Order Book 透過 `OrderMap(order_id -> slot)` + `PriceLevel` + 槽位內嵌侵入式雙向鏈結串列達成 $O(1)$ 撤單與價格優先撮合。
* **Q3 — 行情系統（Feed Handler）與 Gap Fill：**
  * A/B 雙路多播去重 $\rightarrow$ 序號跳號時零拷貝存入環形 Stash 並標記 Order Book 為 `STALE` $\rightarrow$ 微計時器逾時後由背景 TCP Replay 連線補傳 $\rightarrow$ 缺口過大則降級拉取全量 Snapshot 並重播更新的 Stash 增量。
* **Q4 — 交易協定對比（FIX vs. OUCH / ITCH）：**
  * FIX 為自描述 `Tag=Value` 字串協定，具備完備的 Session 序號補傳機制，但解析耗時達微秒級；OUCH / ITCH（及 SBE）為定長二進位協定，無分隔符掃描開銷，解碼僅需數十奈秒，專用於交易所機房託管環境。
* **Q5 — Linux 核心與網路極致調優：**
  * `isolcpus` + `nohz_full` 消除排程切換與時鐘中斷；NUMA 親和性消除跨 Socket 匯流排延遲；關閉 HT 與 C-states 消除核心競爭與深睡眠喚醒尖峰；HugePages 消除 TLB Miss 與 `khugepaged` 停頓；關閉 NIC Interrupt Coalescing 消除批次累積延遲。
* **Q6 — Kernel Bypass 與 FPGA 協作：**
  * Solarflare OpenOnload 在用戶態攔截標準 Socket 走網卡直通；`ef_vi` 與 DPDK 直接操作網卡硬體 Ring Buffer；RDMA 直接讀寫遠端主機記憶體。FPGA 透過 PCIe BAR 與 DMA Ring Buffer 與主機交換資料，卸載風控硬限制檢查與二進位行情解碼。

### Track B：分散式交易與 OKX P2P 決策樹（Q7 – Q12）

* **Q7 — Multi-Region HA 寫入拓撲：** 按業務線或 `fiat_currency` 切分 Home Region 的分片雙活架構，同城同步複製保資料安全，避開跨洲際分散式鎖帶來的百毫秒級寫入延遲。
* **Q8 — 自動化對帳觸發與修復：** 「T+0 準即時流式對帳 + T+1 全量批次對帳」雙層機制；發現差額先自動掛起問題訂單與帳戶出金並告警，僅對明確超時未入帳的安全中間態執行自動補償。
* **Q9 — 階段性狀態確認與重試邊界：** 「非同步回調為主 + 有限次數指數退避主動查詢為輔」，超過最大重試視窗後轉入人工／對帳干預佇列，避免無限重試打垮下游。
* **Q10 — 全階段冪等性實作：** 每個狀態躍遷節點綁定唯一業務流水號（`biz_seq_id + stage`），利用資料庫唯一索引搭配狀態機樂觀鎖（`WHERE status = expected_prev_status`）攔截重複執行。
* **Q11 — OKX P2P 地區規則解耦：** 核心狀態機保留在主服務，將支付校驗、超時計算與風控規則抽象為獨立 Strategy 介面，由動態配置中心下發規則參數與開關熱更新。
* **Q12 — 資料庫與快取層的 `fiat_currency` 隔離粒度：** 混合隔離策略——一般幣種共用分片集群並以 `fiat_currency` 作為 Shard Key 與 Cache Key 前綴；頭部高併發法幣區（如 VND / NGN）配置獨立 DB Instance 與 Redis Cluster 隔離故障半徑。

---

## 5. 過去經驗「Grill-Me」自我深挖實戰題庫（含 Resume 錨點）

以下問題結合 [Resume.md](../../resume/Resume.md) 的**錢包資金安全、高併發分散式系統（~5M QPS / 跨 DC 容錯 / 清算重試鎖競爭根因追蹤）及 Go / Java 開發經驗**進行壓力測試。答題時務必遵守[誠實邊界](README.md#12-誠實邊界-do-not-claim)：講機制的形狀，不洩漏內部系統名稱或監理細節，且不將「高併發錢包」冒充成「HFT 撮合經驗」。

### 維度一：資金安全與帳務一致性

1. **RPC 超時未知態（Unknown State）：** 過去經手資金凍結或扣款鏈路時，若下游帳務服務發生 Read Timeout（實際已扣款但上游收到超時），如何設計狀態機與補償機制確保不重複扣款或誤解凍？
   * *Resume 錨點：* ByteDance 錢包交易一致性 + 清算結算服務重試造成鎖競爭事故排查（可說明重試風暴如何放大鎖競爭與對下游的影響）。
2. **熱點帳戶（Hot Account）鎖競爭：** 面對大量用戶同時搶購或單一商戶高頻進出帳，如何解決資料庫單行鎖瓶頸（如 Redis Lua 預扣、餘額分桶、批次合併入帳）？引入快取預扣後的帳實一致性如何兜底？
   * *Resume 錨點：* ByteDance 錢包資料層 `user_id` 主分片 + 特殊場景改用 `order_id` 分片（對比帳戶熱點 vs 訂單散列分片的取捨）。
3. **自動化對帳實戰：** 過去設計的對帳系統比對哪幾份數據源？T+0 與 T+1 延遲分別是多少？抓到帳實不符 Diff 時如何自動止損？曾抓出過哪種最隱蔽的 Bug？
   * *Resume 錨點：* ByteDance 錢包資料層對帳與跨區合規最終一致性驗證；守則上不講內部數字與監理細節，聚焦在「上游狀態 vs 帳務凍結 vs 複式明細」三方核對形狀。

### 維度二：分散式系統、狀態機與故障隔離

4. **故障半徑隔離（Blast Radius）：** 是否曾遇過單一市場、單一幣種或單一支付通道異常拖垮核心服務？後來如何重構分片鍵（Shard Key）、執行緒池隔離或熔斷降級策略？
   * *Resume 錨點：* ByteDance 跨資料中心資源受限下以 `~50%` 擴容承受 `2x` 單 DC 流量壓測與分片隔離經驗。
5. **MQ 亂序與重複消費：** 當 Kafka / RocketMQ 出現 Consumer Lag 或重試導致「付款成功」與「超時取消」事件亂序到達時，如何透過 Partition Key 保序與資料庫單調遞增 `version` CAS 守住狀態機底線？
   * *Resume 錨點：* ByteDance Kafka / RocketMQ `100k QPS` 訊息吞吐與狀態躍遷冪等設計。
6. **跨區域擴展權衡：** 若將單 Region 資金核心擴展為 Multi-Region HA，最大的資料一致性坑點在哪裡？如何劃分同步複製與非同步複製的邊界？
   * *Resume 錨點：* ByteDance 錢包「新 DC 落地 → EU 資料遷移 → 全球換區合規 → 跨 DC 交易資料備援（降低 2 個職等維護成本）」七階段路線圖。

### 維度三：Go 底層優化與跨 Java 技術棧遷移

7. **底層記憶體思維遷移：** 如何將過去在 Go 中減少 Escape Analysis 逃逸、使用無指標 Slice 與 Object Pool 降低 GC 壓力的經驗，遷移至 JVM Off-Heap 與 LMAX Disruptor 架構？
   * *Resume 錨點：* ByteDance Go (`Kitex/gRPC`) 效能調校 + Change Healthcare 約 4.5 年 Java (`Spring Boot/Batch/Data`) 雙語經驗；可補充「為何 Go 重視無指標值切片 (`noscan`), 而 Java 在極致場景需繞過 12B Header 走 Off-Heap」。
8. **Go Runtime 尾延遲定位：** 在 Go 的 M:N GMP 排程模型下，曾遇過哪些 GC 或 Work Stealing 引起的尾延遲尖峰？當時如何透過 `pprof` / `trace` 定位並優化？
   * *Resume 錨點：* Go 高流量資料層 `99.99%` SLO 與 `2x` 壓測期間的資源瓶頸定位。
9. **跨語言團隊領導力：** 面對以 Java / Spring Boot / Spring Cloud 為主的團隊（如 OKX P2P），如何憑藉分散式系統本質經驗快速主導 Code Review 並排查 JVM 線上生產事故？
   * *Resume 錨點：* Change Healthcare Tech Lead (5 人團隊、建立 Code Review 標準、撰寫共用 EventBus 與 Secret Manager plugin) + ByteDance ~100 場面試與跨團隊框架推廣經驗。

### 維度四：Staff 級別技術決策與工程領導力

10. **架構取捨說服力：** 回顧過去主導過最複雜的系統重構，團隊內部存在哪兩個衝突方案？最終基於什麼量化指標（延遲、吞吐、研發與維運成本）做出取捨並說服團隊？
    * *Resume 錨點：* ByteDance 錢包資料 SDLC 六階段中「第 1 階段容許各服務自建一次性搬遷通道以趕合規死線（短期解），第 5 階段統一收斂傳輸層並以降低 2 個職等維護成本作為商業論證（還債）」；同時注意誠實邊界: 影響力來自框架採用而非匯報線。
11. **業務級 SLI / SLO 監控：** 除了傳統 QPS 與 API 延遲，哪些業務級監控指標（如狀態機 CAS 衝突率、資金凍結/放幣耗時分佈、對帳差額筆數）能比用戶投訴更早發現系統異常？
    * *Resume 錨點：* ByteDance `99.99%` 可用性 SLO + DataDog / Prometheus / Grafana / Jaeger 全鏈路觀測體系。
12. **無重型 2PC 的全鏈路容錯：** 在不依賴 Seata AT 等重型分散式事務框架的前提下，畫出「本地交易 + Outbox + MQ + 冪等消費」全鏈路時序，指出最脆弱的單點與降級方案。
    * *Resume 錨點：* 結合 Go/Java 交易一致性與 Kafka/RocketMQ 非同步解耦實戰，清楚點出 Outbox Relay 延遲、下游消費者積壓與人工/對帳兜底機制。
