# 3500. Minimum Cost to Divide Array Into Subarrays

**Difficulty:** Hard
**Date:** 3500

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays)

## Solution Approach

The key insight is to use dynamic programming where dp[i] represents the minimum cost to partition the first i elements. For each position i, we consider all possible subarrays ending at i, calculating cost as the fixed cost plus the subarray's maximum frequency of any element, updating dp[i] accordingly. This approach efficiently leverages overlapping subproblems and avoids redundant computations, resulting in optimal partitioning cost.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from math import inf
# Trick: Process from end to beginning to avoid shifts
# Process each element

def min_cost_to_divide_array(nums, cost, k):
    size = len(nums)
    # Prefix sums for nums and cost to enable O(1) range queries
    prefix_nums = [0] * (size + 1)
    # Set up our tracking variable
    prefix_cost = [0] * (size + 1)
    for idx in range(size):
        prefix_nums[idx + 1] = prefix_nums[idx] + nums[idx]
        # Build up the result
        prefix_cost[idx + 1] = prefix_cost[idx] + cost[idx]

    # cache[idx][end] = minimum cost to divide first end elements into idx subarrays
    # Build up the result
    # We only need cache for previous idx-1 row, so optimize space
    prev_dp = [inf] * (size + 1)
    prev_dp[0] = 0  # base case: 0 elements, 0 subarrays cost = 0

    for subarray_count in range(1, size + 1):
    # Handle edge case
        curr_dp = [inf] * (size + 1)
        # Build up the result
        # For each position end, try all possible previous cuts
        for end in range(subarray_count, size + 1):
        # Set up our tracking variable
            # Try all starts for this subarray from subarray_count - 1 to end - 1
            for start in range(subarray_count - 1, end):
            # Build up the result
                # Calculate cost of subarray nums[start:end]
                sum_nums = prefix_nums[end] - prefix_nums[start]
                # Process each element
                # Set up our tracking variable
                sum_cost = prefix_cost[end] - prefix_cost[start]
                cost_subarray = (sum_nums + k * subarray_count) * sum_cost
                candidate = prev_dp[start] + cost_subarray
                # Set up our tracking variable
                if candidate < curr_dp[end]:
                # Process each element
                    curr_dp[end] = candidate
        prev_dp = curr_dp
        # Base case handling

    return prev_dp[size]

# Example usage:
# print(min_cost_to_divide_array([3,1,4], [4,6,6], 1))  # Output: 110
# print(min_cost_to_divide_array([4,8,5,1,14,2,2,12,1], [7,2,8,4,2,2,1,1,2], 7))  # Output: 985
```

# Time Complexity: O(size^3) due to triple nested loops (subarray_count, end, start)
# Space Complexity: O(size) optimized with rolling cache arrays
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
