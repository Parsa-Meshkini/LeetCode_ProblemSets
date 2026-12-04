# 3884. First Matching Character From Both Ends

**Difficulty:** Easy
**Date:** 3884

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/first-matching-character-from-both-ends)

## Solution Approach

The approach uses two pointers starting from both ends of the string, moving inward until matching characters are found. This works efficiently by eliminating unnecessary comparisons within the string, achieving O(n) time complexity by leveraging the direct scanning from both ends simultaneously.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
def first_matching_char_from_both_ends(s: str) -> int:
# Key insight: Use hashmap to track seen elements

    length = len(s)
    # Build up the result
    # Iterate over each index and compare character with its counterpart from the end
    for idx in range(length):
        if s[idx] == s[length - idx - 1]:
            return idx
    return -1

# Time complexity: O(size), where size is the length of the string
# Space complexity: O(1), no extra space used
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
