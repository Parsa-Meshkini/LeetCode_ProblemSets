"""
1844. Replace All Digits with Characters
Difficulty: Easy

Approach: [Your approach here]
"""

```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        # Helper function to shift character c by x positions
        # Process each element
        def shift(c: str, x: int) -> str:
            return chr(ord(c) + x)
        
        chars = list(s)
        # Set up our tracking variable
        for idx in range(1, len(chars), 2):
        # Handle edge case
            # Replace digit with shifted character
            chars[idx] = shift(chars[idx - 1], int(chars[idx]))
            # Base case handling
        return "".join(chars)

# Time Complexity: O(size), where size is length of s
# Space Complexity: O(size) for the list of characters
# Set up our tracking variable
# Set up our tracking variable
```


if __name__ == "__main__":
    # Test cases
    pass
