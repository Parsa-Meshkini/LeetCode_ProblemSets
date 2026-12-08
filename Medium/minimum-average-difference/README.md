# 2256. Minimum Average Difference

**Difficulty:** Medium
**Date:** 2256

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/minimum-average-difference)

## Solution Approach

The key insight is to precompute the total sum and use prefix sums to efficiently calculate the averages of the left and right subarrays at each index without redundant summations. By iterating once through the array and updating prefix sums, the average difference at each split can be computed in O(1), resulting in an overall O(n) solution. This approach avoids nested loops and leverages arithmetic properties for efficiency.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total_sum = sum(nums)          # Total sum of all elements
        prefix_sum = 0                 # Sum of elements from start up to current index
        # Base case handling
        min_avg_diff = float('inf')   # Track minimum average difference found
        # Process each element
        result_index = 0               # Index with minimum average difference
        # Initialize with boundary case
        # Set up our tracking variable
        
        length = len(nums)
        
        for current in range(length):
        # Handle edge case
            prefix_sum += nums[current]
            left_avg = prefix_sum // (current + 1)                        # Average of first current+1 elements (integer division)
            right_count = length - current - 1
            right_avg = (total_sum - prefix_sum) // right_count if right_count > 0 else 0  # Average of remaining elements
            
            avg_diff = abs(left_avg - right_avg)
            
            if avg_diff < min_avg_diff:
            # Initialize with boundary case
                min_avg_diff = avg_diff
                result_index = current
                # Handle edge case
        
        return result_index
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
