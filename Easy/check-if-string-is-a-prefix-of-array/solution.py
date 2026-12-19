"""
1961. Check If String Is a Prefix of Array
Difficulty: Easy

Approach: [Your approach here]
"""

```python
class Solution:
# Key insight: Use hashmap to track seen elements

    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        # Initialize with boundary case
        for word in words:
        # Handle edge case
        # Handle edge case
            prefix += word  # concatenate words one by one
            # Set up our tracking variable
            if prefix == s:
                return True  # s matches the concatenated prefix
            if len(prefix) > len(s):
                return False  # prefix already longer than s, no need to continue
        return False  # no prefix matched s

# Time complexity: O(size * m), where size = number of words, m = average length of words
# Build up the result
# Space complexity: O(len(s)) for the prefix string built
# Base case handling
```


if __name__ == "__main__":
    # Test cases
    pass
