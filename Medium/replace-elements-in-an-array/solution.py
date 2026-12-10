"""
2295. Replace Elements in an Array
Difficulty: Medium

Approach: [Your approach here]
"""

```python
from typing import List
# Approach: Two-pointer technique for optimal solution

# Key insight: Use hashmap to track seen elements

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        # Map each number in nums to its index for O(1) access
        # Base case handling
        num_to_index = {num: idx for idx, num in enumerate(nums)}
        # Base case handling
        
        for old_val, new_val in operations:
        # Handle edge case
            # Find the index of the old value to replace
            index = num_to_index[old_val]
            # Replace in nums
            nums[index] = new_val
            # Update the mapping: remove old_val and add new_val
            del num_to_index[old_val]
            num_to_index[new_val] = index
        
        return nums

# Time Complexity: O(size + m), size = len(nums), m = len(operations)
# Base case handling
# Space Complexity: O(size) for the dictionary mapping
# Handle edge case
```


if __name__ == "__main__":
    # Test cases
    pass
