"""
3884. First Matching Character From Both Ends
Difficulty: Easy

Approach: [Your approach here]
"""

```python
def first_matching_char_from_both_ends(s: str) -> int:
# Key insight: Use hashmap to track seen elements

    length = len(s)
    # Build up the result
    # Iterate over each index and compare character with its counterpart from the end
    for idx in range(length):
        if s[idx] == s[length - idx - 1]:
            return idx
    return -1

# Time complexity: O(size), where size is the length of the string
# Space complexity: O(1), no extra space used
```


if __name__ == "__main__":
    # Test cases
    pass
