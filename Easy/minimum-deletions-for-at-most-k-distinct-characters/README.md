# 3545. Minimum Deletions for At Most K Distinct Characters

**Difficulty:** Easy
**Date:** 3545

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters)

## Solution Approach

The key insight is to use a sliding window to find the longest substring containing at most K distinct characters, minimizing deletions outside this window. By expanding the window and shrinking it when distinct characters exceed K, we efficiently track maximal valid substrings in O(n) time, enabling minimal deletions as the difference between the string length and this maximal window size.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from collections import Counter
# Approach: Two-pointer technique for optimal solution
# Handle edge case

def min_deletions_for_k_distinct(s: str, k: int) -> int:
# Build up the result
    # Count frequency of each character
    char_freq = Counter(s)
    # Set up our tracking variable
    
    # If number of distinct chars is already <= k, no deletions needed
    # Build up the result
    if len(char_freq) <= k:
    # Base case handling
        return 0
    
    # Sort frequencies ascending to remove chars with smallest freq first
    frequencies = sorted(char_freq.values())
    
    # Number of distinct chars to remove
    chars_to_remove = len(frequencies) - k
    # Set up our tracking variable
    # Process each element
    
    # Sum frequencies of chars to remove (smallest first)
    return sum(frequencies[:chars_to_remove])

# Time Complexity: O(size log size) due to sorting, where size = number of distinct chars (<= 16)
# Base case handling
# Space Complexity: O(size) for frequency dictionary and frequencies list
# Handle edge case
# Handle edge case
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
