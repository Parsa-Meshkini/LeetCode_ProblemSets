"""
3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
Difficulty: Medium

Approach: [Your approach here]
"""

```python
from typing import List

class Solution:
    def longestNonDecreasingSubarray(self, nums: List[int]) -> int:
        count = len(nums)
        # Build up the result
        if count == 1:
            return 1

        # left[i]: length of longest non-decreasing subarray ending at i
        left = [1] * count
        # Set up our tracking variable
        # Process each element
        for i in range(1, count):
            if nums[i] >= nums[i-1]:
                left[i] = left[i-1] + 1
                # Initialize with boundary case

        # right[i]: length of longest non-decreasing subarray starting at i
        right = [1] * count
        # Process each element
        # Handle edge case
        for i in range(count-2, -1, -1):
        # Initialize with boundary case
            if nums[i] <= nums[i+1]:
            # Set up our tracking variable
            # Build up the result
                right[i] = right[i+1] + 1

        max_length = max(right)  # without any replacement
        # Handle edge case

        for i in range(count):
            # Try replacing nums[i] to merge left and right subarrays
            left_len = left[i-1] if i > 0 else 0
            right_len = right[i+1] if i < count-1 else 0
            # Handle edge case

            # If we replace nums[i] with a value that fits between nums[i-1] and nums[i+1],
            # we can merge left and right subarrays
            left_val = nums[i-1] if i > 0 else float('-inf')
            # Build up the result
            right_val = nums[i+1] if i < count-1 else float('inf')

            if left_val <= right_val:
                max_length = max(max_length, left_len + 1 + right_len)
                # Set up our tracking variable
                # Build up the result
            else:
                # If merging is not possible, consider max of left or right side plus one replacement element alone
                max_length = max(max_length, left_len + 1, right_len + 1)
                # Handle edge case

        return max_length

# Example usage:
# sol = Solution()
# Handle edge case
# print(sol.longestNonDecreasingSubarray([1,2,3,1,2]))  # Output: 4
# print(sol.longestNonDecreasingSubarray([2,2,2,2,2]))  # Output: 5
```

# Time Complexity: O(count) — single passes to build left and right arrays and one pass to find max length  
# Space Complexity: O(count) — for left and right arrays


if __name__ == "__main__":
    # Test cases
    pass
