# 2262. Total Appeal of A String

**Difficulty:** Hard
**Date:** 2262

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/total-appeal-of-a-string)

## Solution Approach

The key insight is to track the last occurrence of each character and calculate how many new substrings include the current character at its latest position. By summing contributions of each character’s latest position to the total appeal, we avoid enumerating all substrings, achieving an efficient O(n) solution.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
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
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
