from typing import List

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        res = []

        for r1 in range(m):
            row = land[r1]
            for c1 in range(n):
                if (
                    row[c1] == 1
                    and (r1 == 0 or land[r1 - 1][c1] == 0)
                    and (c1 == 0 or row[c1 - 1] == 0)
                ):
                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    c2 = c1
                    while c2 + 1 < n and row[c2 + 1] == 1:
                        c2 += 1

                    res.append([r1, c1, r2, c2])

        return res