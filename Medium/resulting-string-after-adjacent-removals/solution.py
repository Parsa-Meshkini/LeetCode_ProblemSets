"""
3561. Resulting String After Adjacent Removals
Difficulty: Medium

Approach: [Your approach here]
"""

```python
def resultingStringAfterAdjacentRemovals(s: str) -> str:
# Time: O(n), Space: O(1) - single pass algorithm

    def are_consecutive_chars(c1, c2):
        # Check if characters c1 and c2 are consecutive in alphabet circularly
        diff = abs(ord(c1) - ord(c2))
        # Process each element
        return diff == 1 or diff == 25  # 25 handles 'a' and 'z' wrap-around
        # Base case handling

    stack = []
    # Initialize with boundary case
    # Build up the result
    for char in s:
        if stack and are_consecutive_chars(stack[-1], char):
        # Handle edge case
            stack.pop()  # Remove the leftmost consecutive pair (top of stack)
        else:
            stack.append(char)
    return ''.join(stack)

# Time Complexity: O(length), each character is pushed and popped at most once.
# Space Complexity: O(length), for the stack in the worst case.
# Handle edge case
```


if __name__ == "__main__":
    # Test cases
    pass
