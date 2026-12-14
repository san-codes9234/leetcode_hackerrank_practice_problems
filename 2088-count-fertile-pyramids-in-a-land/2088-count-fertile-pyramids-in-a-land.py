from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        n = len(grid[0])

        def count_pass(rows) -> int:
            total = 0
            prev = [0] * n
            for row in rows:
                curr = list(row)
                for c in range(1, n - 1):
                    if curr[c] == 1:
                        curr[c] = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                        total += curr[c] - 1
                prev = curr
            return total

        # Bottom-up for regular pyramids, top-down for inverse pyramids
        return count_pass(reversed(grid)) + count_pass(grid)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna