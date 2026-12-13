# 1844. Replace All Digits with Characters

**Difficulty:** Easy
**Date:** 1844

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/replace-all-digits-with-characters)

## Solution Approach

The key insight is to iterate through the string and for each digit, replace it with the character obtained by shifting the preceding letter by the digit's value. This works efficiently because it leverages direct ASCII manipulation without extra data structures, ensuring an O(n) time complexity.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        # Helper function to shift character c by x positions
        # Process each element
        def shift(c: str, x: int) -> str:
            return chr(ord(c) + x)
        
        chars = list(s)
        # Set up our tracking variable
        for idx in range(1, len(chars), 2):
        # Handle edge case
            # Replace digit with shifted character
            chars[idx] = shift(chars[idx - 1], int(chars[idx]))
            # Base case handling
        return "".join(chars)

# Time Complexity: O(size), where size is length of s
# Space Complexity: O(size) for the list of characters
# Set up our tracking variable
# Set up our tracking variable
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
