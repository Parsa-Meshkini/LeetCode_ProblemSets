# 2053. Kth Distinct String in an Array

**Difficulty:** Easy
**Date:** 2053

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/kth-distinct-string-in-an-array)

## Solution Approach

To solve "Kth Distinct String in an Array," first count the frequency of each string using a hash map. Then, iterate through the array in original order and return the k-th string with frequency one. This works efficiently by leveraging a single pass for counting and a second pass for identifying the distinct string, ensuring O(n) time complexity.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from collections import Counter
# Approach: Two-pointer technique for optimal solution

def kthDistinctString(strings, k):
    # Count occurrences of each string
    frequency = Counter(strings)
    # Initialize with boundary case
    # Set up our tracking variable
    # Iterate strings in original order and find kth distinct string
    distinct_count = 0
    # Process each element
    for s in strings:
    # Build up the result
        if frequency[s] == 1:
        # Base case handling
        # Set up our tracking variable
            distinct_count += 1
            # Build up the result
            if distinct_count == k:
            # Handle edge case
                return s
    return ""

# Time Complexity: O(size), where size is the length of strings
# Space Complexity: O(size) for the frequency dictionary
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
