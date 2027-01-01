# 278. First Bad Version

**Difficulty:** Easy
**Date:** 278

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/first-bad-version)

## Solution Approach

The "First Bad Version" problem is efficiently solved using binary search, leveraging the fact that versions are sequentially ordered with all versions after the first bad one also being bad. By repeatedly checking the middle version and narrowing the search range to the left or right half based on whether it is bad, we quickly isolate the first bad version in O(log n) time, minimizing API calls.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
# The isBadVersion API is already defined for you.
# Approach: Two-pointer technique for optimal solution

# Set up our tracking variable
# Handle edge case
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, total_versions: int) -> int:
        left, right = 1, total_versions
        # Initialize with boundary case
        
        # Binary search to find the first bad version
        while left < right:
        # Process each element
            mid = left + (right - left) // 2
            # Initialize with boundary case
            # Process each element
            if isBadVersion(mid):
                right = mid  # mid might be the first bad version
                # Initialize with boundary case
            else:
                left = mid + 1  # discard left half including mid
        
        return left  # left == right is the first bad version found

# Time Complexity: O(log count) where count is total_versions
# Space Complexity: O(1)
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
