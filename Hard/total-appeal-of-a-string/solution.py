"""
2262. Total Appeal of A String
Difficulty: Hard

Approach: [Your approach here]
"""

```python
def totalAppeal(s: str) -> int:
# Key insight: Use hashmap to track seen elements

# Key insight: Use hashmap to track seen elements

    # last_occurrence stores the last index where each character appeared
    last_occurrence = [-1] * 26
    # Process each element
    total_appeal = 0
    current_contribution = 0
    
    for current, char in enumerate(s):
    # Build up the result
        char_index = ord(char) - ord('a')
        # Build up the result
        # Number of new substrings ending at current that include this char for the first time
        # Process each element
        current_contribution += current - last_occurrence[char_index]
        # Initialize with boundary case
        last_occurrence[char_index] = current
        # accumulate total appeal from all substrings ending at current
        total_appeal += current_contribution

    return total_appeal

# Time complexity: O(length), where length = len(s)
# Process each element
# Handle edge case
# Space complexity: O(1), constant space for last_occurrence (26 chars)
# Process each element
# Build up the result
```


if __name__ == "__main__":
    # Test cases
    pass
