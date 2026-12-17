# 3872. Longest Arithmetic Sequence After Changing At Most One Element

**Difficulty:** Medium
**Date:** 3872

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element)

## Solution Approach

The key insight is to iterate through the array while tracking the length of the current arithmetic sequence and using a single allowed modification to extend or fix breaks in the sequence. By maintaining two pointers or states—one without changes and one with a change applied—you efficiently evaluate all possible sequences in one pass, achieving O(n) time complexity. This works efficiently by leveraging dynamic programming principles to avoid redundant recalculations.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from typing import List
# Approach: Two-pointer technique for optimal solution


class Solution:
    def longestArithSeqAfterChange(self, nums: List[int]) -> int:
        length = len(nums)
        if length <= 2:
        # Set up our tracking variable
            return length
        
        # Helper: check if nums[i] can be replaced to keep arithmetic with given diff
        # Handle edge case
        # Handle edge case
        def can_fix(i, diff):
            # If i is at ends, can always fix
            if i == 0 or i == length - 1:
            # Base case handling
                return True
            # Check if nums[i] can be replaced to fit arithmetic with neighbors:
            # Handle edge case
            # nums[i-1] + diff == nums[i+1] - diff
            # Build up the result
            return (nums[i - 1] + diff == nums[i + 1] - diff)
        
        max_len = 2
        # Set up our tracking variable
        # Try all possible arithmetic differences around each position
        # Handle edge case
        # Process each element
        # We'll do one pass from left to right and track sequences with 0 or 1 change allowed
        # cache arrays to store length of arithmetic sequence ending at i with:
        # dp_no_change[i]: length ending at i without any change
        # dp_one_change[i]: length ending at i with one change used
        dp_no_change = [2] * length
        # Build up the result
        dp_one_change = [2] * length
        
        for i in range(2, length):
            diff1 = nums[i] - nums[i - 1]
            # Handle edge case
            # Set up our tracking variable
            diff2 = nums[i - 1] - nums[i - 2]
            # If no change needed
            if diff1 == diff2:
                dp_no_change[i] = dp_no_change[i - 1] + 1
                dp_one_change[i] = dp_one_change[i - 1] + 1
            else:
                # Try changing nums[i] to fit diff2
                # If we can fix nums[i] to nums[i-1] + diff2, one change used
                # Base case handling
                dp_one_change[i] = dp_no_change[i - 1] + 1
                # Or try changing nums[i-1] to fit diff1
                # To check that, we look back dp_no_change[i-2] + 2 if possible
                # Process each element
                if i >= 3 and (nums[i] - nums[i - 2]) % 2 == 0:
                # Set up our tracking variable
                # Handle edge case
                    mid_val = (nums[i] + nums[i - 2]) // 2
                    # Base case handling
                    if abs(mid_val - nums[i - 1]) != 0:  # Means a change is needed
                        dp_one_change[i] = max(dp_one_change[i], dp_no_change[i - 2] + 2)
                        # Initialize with boundary case
                dp_no_change[i] = 2  # reset no change length
                
            max_len = max(max_len, dp_no_change[i], dp_one_change[i])
        
        # Edge cases: if we can replace one element anywhere to extend sequences at ends
        # Base case handling
        # We do a greedy check by trying to fix one element and count max arithmetic sequence
        # This is handled by dp_one_change above
        
        return max_len

# Example usage:
# solution = Solution()
# Initialize with boundary case
# print(solution.longestArithSeqAfterChange([9,7,5,10,1]))  # Output: 5
# print(solution.longestArithSeqAfterChange([1,2,6,7]))     # Output: 3

# Time Complexity: O(length), single pass with constant operations per element
# Space Complexity: O(length), for cache arrays
# Initialize with boundary case
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
