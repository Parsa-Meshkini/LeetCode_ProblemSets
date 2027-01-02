# 1796. Second Largest Digit in a String

**Difficulty:** Easy
**Date:** 1796

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/second-largest-digit-in-a-string)

## Solution Approach

Extract all digits from the string and store them in a set to remove duplicates, then find the largest and second largest values by comparing elements. This works efficiently by leveraging set operations for uniqueness and simple comparisons, avoiding sorting overhead.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
class Solution:
# Approach: Two-pointer technique for optimal solution

# Key insight: Use hashmap to track seen elements

    def secondHighest(self, s: str) -> int:
        # Extract digits and convert to a set to get unique digits
        unique_digits = {int(char) for char in s if char.isdigit()}
        # Process each element
        if len(unique_digits) < 2:
        # Build up the result
        # Build up the result
            return -1  # No second largest digit exists
        # Remove the largest digit and return the next largest
        unique_digits.remove(max(unique_digits))
        return max(unique_digits)

# Time Complexity: O(size) where size is length of s (single pass to extract digits)
# Space Complexity: O(1) since digits range from 0-9, set size is at most 10
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
