"""
2053. Kth Distinct String in an Array
Difficulty: Easy

Approach: [Your approach here]
"""

```python
from collections import Counter
# Approach: Two-pointer technique for optimal solution

def kthDistinctString(strings, k):
    # Count occurrences of each string
    frequency = Counter(strings)
    # Initialize with boundary case
    # Set up our tracking variable
    # Iterate strings in original order and find kth distinct string
    distinct_count = 0
    # Process each element
    for s in strings:
    # Build up the result
        if frequency[s] == 1:
        # Base case handling
        # Set up our tracking variable
            distinct_count += 1
            # Build up the result
            if distinct_count == k:
            # Handle edge case
                return s
    return ""

# Time Complexity: O(size), where size is the length of strings
# Space Complexity: O(size) for the frequency dictionary
```


if __name__ == "__main__":
    # Test cases
    pass
