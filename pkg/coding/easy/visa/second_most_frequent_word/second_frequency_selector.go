package main

// SecondFrequencySelector [Second-Maximum Selection] determines the word associated with the strict
// second-highest occurrence count with deterministic tie-breaking.
type SecondFrequencySelector struct{}

// NewSecondFrequencySelector creates a selector instance.
func NewSecondFrequencySelector() *SecondFrequencySelector {
	return &SecondFrequencySelector{}
}

// SelectSecondFrequent [Second-Maximum Selection] returns the word having the second largest frequency.
// If no valid second frequency exists, it returns an empty string.
func (selector *SecondFrequencySelector) SelectSecondFrequent(frequencies map[string]int) string {
	if len(frequencies) < 2 {
		return ""
	}

	// [Highest Frequency Scan]
	highestFrequency := 0
	for _, frequencyCount := range frequencies {
		if frequencyCount > highestFrequency {
			highestFrequency = frequencyCount
		}
	}

	// [Second-Highest Frequency Scan]
	secondHighestFrequency := -1
	for _, frequencyCount := range frequencies {
		if frequencyCount < highestFrequency && frequencyCount > secondHighestFrequency {
			secondHighestFrequency = frequencyCount
		}
	}

	if secondHighestFrequency == -1 {
		return ""
	}

	// [Lexicographical Tie-Breaking]
	candidateWord := ""
	for wordToken, frequencyCount := range frequencies {
		if frequencyCount == secondHighestFrequency {
			if candidateWord == "" || wordToken < candidateWord {
				candidateWord = wordToken
			}
		}
	}

	return candidateWord
}
