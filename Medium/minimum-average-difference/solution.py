"""
2256. Minimum Average Difference
Difficulty: Medium

Approach: [Your approach here]
"""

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


if __name__ == "__main__":
    # Test cases
    pass
