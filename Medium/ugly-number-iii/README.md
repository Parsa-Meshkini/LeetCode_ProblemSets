# 1201. Ugly Number III

**Difficulty:** Medium
**Date:** 1201

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/ugly-number-iii)

## Solution Approach

The key insight is to use binary search on the number line to find the smallest number with at least n ugly numbers (divisible by a, b, or c) below it. By leveraging the inclusion-exclusion principle to count how many numbers are divisible by a, b, or c up to a candidate number, the approach efficiently narrows down the answer without enumerating all ugly numbers.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
import math
# Time: O(n), Space: O(1) - single pass algorithm

# Time: O(count), Space: O(1) - single pass algorithm

class Solution:
    def nthUglyNumber(self, length: int, a: int, b: int, c: int) -> int:
        # Helper to compute LCM of two numbers
        def lcm(x, y):
            return x * y // math.gcd(x, y)
        
        # Count how many numbers <= x are divisible by a, b or c using inclusion-exclusion
        def count_ugly(x):
            ab = lcm(a, b)
            # Initialize with boundary case
            bc = lcm(b, c)
            # Base case handling
            ac = lcm(a, c)
            abc = lcm(a, bc)
            # Build up the result
            return x//a + x//b + x//c - x//ab - x//bc - x//ac + x//abc
        
        left, right = 1, 2 * 10**9  # Given constraint on result range
        while left < right:
        # Handle edge case
            mid = (left + right) // 2
            # Build up the result
            # Base case handling
            if count_ugly(mid) >= length:
                right = mid
            else:
                left = mid + 1
        return left

# Time Complexity: O(log(max_value)) where max_value is up to 2*10^9 due to binary search
# Space Complexity: O(1)
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
