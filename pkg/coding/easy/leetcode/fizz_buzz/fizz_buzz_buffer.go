package main

import (
	"bytes"
	"io"
	"strconv"
)

// FizzBuzzBuffer [Single-Flush Byte Buffering] provides a high-performance in-memory accumulator for formatting
// the FizzBuzz sequence into a byte buffer to eliminate repeated I/O syscalls.
type FizzBuzzBuffer struct {
	byteBuffer bytes.Buffer
}

// NewFizzBuzzBuffer [Buffer Pre-allocation] initializes a FizzBuzzBuffer with pre-allocated capacity based on the upper limit.
func NewFizzBuzzBuffer(upperLimit int) *FizzBuzzBuffer {
	if upperLimit <= 0 {
		return &FizzBuzzBuffer{}
	}
	// Estimate average bytes per line: digits or "Fizz"/"Buzz"/"FizzBuzz" plus newline (approx 6-8 bytes).
	const estimatedBytesPerLine = 8
	bufferInstance := &FizzBuzzBuffer{}
	bufferInstance.byteBuffer.Grow(upperLimit * estimatedBytesPerLine)
	return bufferInstance
}

// AppendNumber [Divisibility Classification] evaluates the FizzBuzz condition for currentNumber and writes the token into the buffer.
func (bufferInstance *FizzBuzzBuffer) AppendNumber(currentNumber int) {
	isDivisibleByThree := currentNumber%3 == 0
	isDivisibleByFive := currentNumber%5 == 0

	switch {
	case isDivisibleByThree && isDivisibleByFive:
		bufferInstance.byteBuffer.WriteString("FizzBuzz\n")
	case isDivisibleByThree:
		bufferInstance.byteBuffer.WriteString("Fizz\n")
	case isDivisibleByFive:
		bufferInstance.byteBuffer.WriteString("Buzz\n")
	default:
		bufferInstance.byteBuffer.WriteString(strconv.Itoa(currentNumber))
		bufferInstance.byteBuffer.WriteByte('\n')
	}
}

// PopulateRange [Buffered Sequence Generation] formats and appends all numbers from 1 to upperLimit into the buffer.
func (bufferInstance *FizzBuzzBuffer) PopulateRange(upperLimit int) {
	for currentNumber := 1; currentNumber <= upperLimit; currentNumber++ {
		// [Divisibility Classification]
		bufferInstance.AppendNumber(currentNumber)
	}
}

// Bytes returns the internal accumulated bytes.
func (bufferInstance *FizzBuzzBuffer) Bytes() []byte {
	return bufferInstance.byteBuffer.Bytes()
}

// String returns the internal accumulated buffer content as a string.
func (bufferInstance *FizzBuzzBuffer) String() string {
	return bufferInstance.byteBuffer.String()
}

// Len returns the number of buffered bytes.
func (bufferInstance *FizzBuzzBuffer) Len() int {
	return bufferInstance.byteBuffer.Len()
}

// FlushTo [Single-Flush I/O Write] writes the entire accumulated buffer to the destination writer in exactly one write call.
func (bufferInstance *FizzBuzzBuffer) FlushTo(destinationWriter io.Writer) (int, error) {
	if bufferInstance.byteBuffer.Len() == 0 {
		return 0, nil
	}
	bytesWritten, writeError := destinationWriter.Write(bufferInstance.byteBuffer.Bytes())
	return bytesWritten, writeError
}
