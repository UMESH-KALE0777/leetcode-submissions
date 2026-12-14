from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if m < 2 or n < 3:
            return 0

        def count_upright(matrix: List[List[int]]) -> int:
            total = 0
            dp = list(matrix[-1])

            for r in range(m - 2, -1, -1):
                row = matrix[r]
                curr = list(row)
                for c in range(1, n - 1):
                    if row[c]:
                        height = 1 + min(dp[c - 1], dp[c], dp[c + 1])
                        curr[c] = height
                        total += height - 1
                dp = curr

            return total

        return count_upright(grid) + count_upright(grid[::-1])