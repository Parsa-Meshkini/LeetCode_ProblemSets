# 3894. Traffic Signal Color

**Difficulty:** Easy
**Date:** 3894

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/traffic-signal-color)

## Solution Approach

The key insight is to use the total cycle duration (sum of red, yellow, and green times) to determine the signal color at any given time by taking the current time modulo the cycle length. This approach efficiently maps any time to its corresponding phase without simulating each second, enabling constant-time color retrieval.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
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
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
