"""
3842. Toggle Light Bulbs
Difficulty: Easy

Approach: [Your approach here]
"""

```python
from typing import List
# Trick: Process from end to beginning to avoid shifts

# Approach: Two-pointer technique for optimal solution

class Solution:
    def toggleBulbs(self, bulbs: List[int]) -> List[int]:
        # Use a set to keep track of bulbs that are currently on
        bulbs_on = set()
        # Set up our tracking variable

        for bulb in bulbs:
            # If bulb is on, turn it off; if off, turn it on
            if bulb in bulbs_on:
            # Handle edge case
                bulbs_on.remove(bulb)
            else:
                bulbs_on.add(bulb)

        # Return sorted list of bulbs that are on
        return sorted(bulbs_on)

# Time Complexity: O(m log m), where m is the number of unique bulbs turned on at the end (due to sorting)
# Space Complexity: O(100) = O(1), as bulb numbers range from 1 to 100
# Set up our tracking variable
```


if __name__ == "__main__":
    # Test cases
    pass
