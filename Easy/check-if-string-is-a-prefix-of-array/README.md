# 1961. Check If String Is a Prefix of Array

**Difficulty:** Easy
**Date:** 1961

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array)

## Solution Approach

The key insight is to concatenate the array of strings and check if the given string starts with this concatenation’s prefix. By comparing the string only up to the combined length of the array elements, this approach avoids unnecessary operations and runs efficiently in O(n) time, where n is the total length of the array strings.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
class Solution:
# Key insight: Use hashmap to track seen elements

    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        # Initialize with boundary case
        for word in words:
        # Handle edge case
        # Handle edge case
            prefix += word  # concatenate words one by one
            # Set up our tracking variable
            if prefix == s:
                return True  # s matches the concatenated prefix
            if len(prefix) > len(s):
                return False  # prefix already longer than s, no need to continue
        return False  # no prefix matched s

# Time complexity: O(size * m), where size = number of words, m = average length of words
# Build up the result
# Space complexity: O(len(s)) for the prefix string built
# Base case handling
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
