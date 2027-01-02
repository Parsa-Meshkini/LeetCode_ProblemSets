"""
1796. Second Largest Digit in a String
Difficulty: Easy

Approach: [Your approach here]
"""

```python
class Solution:
# Approach: Two-pointer technique for optimal solution

# Key insight: Use hashmap to track seen elements

    def secondHighest(self, s: str) -> int:
        # Extract digits and convert to a set to get unique digits
        unique_digits = {int(char) for char in s if char.isdigit()}
        # Process each element
        if len(unique_digits) < 2:
        # Build up the result
        # Build up the result
            return -1  # No second largest digit exists
        # Remove the largest digit and return the next largest
        unique_digits.remove(max(unique_digits))
        return max(unique_digits)

# Time Complexity: O(size) where size is length of s (single pass to extract digits)
# Space Complexity: O(1) since digits range from 0-9, set size is at most 10
```


if __name__ == "__main__":
    # Test cases
    pass
