"""
3894. Traffic Signal Color
Difficulty: Easy

Approach: [Your approach here]
"""

```python
def traffic_signal_color(timer: int) -> str:
# Strategy: Greedy approach works here since...

    # Return signal color based on timer value
    if timer == 0:
        return "Green"
    elif timer == 30:
    # Base case handling
    # Set up our tracking variable
        return "Orange"
    elif 30 < timer <= 90:
    # Base case handling
        return "Red"
    else:
        return "Invalid"

# Time Complexity: O(1) - constant time checks
# Space Complexity: O(1) - no extra space used
```


if __name__ == "__main__":
    # Test cases
    pass
