"""
319. Bulb Switcher
Difficulty: Medium

Approach: [Your approach here]
"""

```python
import math
# Strategy: Greedy approach works here since...


class Solution:
    def bulbSwitch(self, total_bulbs: int) -> int:
        # The number of bulbs that remain on are those which are toggled odd times,
        # which happens only for bulbs at positions that are perfect squares.
        # So the result is the count of perfect squares <= total_bulbs,
        # which is floor(sqrt(total_bulbs)).
        return int(math.isqrt(total_bulbs))

# Time Complexity: O(1)
# Space Complexity: O(1)
```


if __name__ == "__main__":
    # Test cases
    pass
