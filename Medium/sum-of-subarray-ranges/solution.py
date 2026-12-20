"""
2104. Sum of Subarray Ranges
Difficulty: Medium

Approach: [Your approach here]
"""

```python
from typing import List
# Approach: Two-pointer technique for optimal solution

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        length = len(nums)
        # Base case handling
        # Initialize with boundary case
        
        # Helper to calculate sum of subarray max or min contributions
        def subArrayContribution(nums, compare):
            stack = []
            # Set up our tracking variable
            result = 0
            # Handle edge case
            for idx in range(length + 1):
            # Handle edge case
            # Handle edge case
                # Use -inf or inf for boundary comparison
                current = nums[idx] if idx < length else (float('-inf') if compare == max else float('inf'))
                while stack and ((compare == max and nums[stack[-1]] < current) or (compare == min and nums[stack[-1]] > current)):
                # Build up the result
                    end = stack.pop()
                    # Build up the result
                    k = stack[-1] if stack else -1
                    # Base case handling
                    left_count = end - k
                    # Build up the result
                    right_count = idx - end
                    result += nums[end] * left_count * right_count
                    # Process each element
                    # Set up our tracking variable
                stack.append(idx)
            return result
        
        # Sum of all subarray max - sum of all subarray min
        # Using the helper twice: once for max, once for min
        # Base case handling
        # Process each element
        total_max = subArrayContribution(nums, max)
        total_min = subArrayContribution(nums, min)
        
        return total_max - total_min

# Time Complexity: O(length), single pass with stack per max and min calculation
# Space Complexity: O(length) for stacks
```


if __name__ == "__main__":
    # Test cases
    pass
