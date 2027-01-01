"""
278. First Bad Version
Difficulty: Easy

Approach: [Your approach here]
"""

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


if __name__ == "__main__":
    # Test cases
    pass
