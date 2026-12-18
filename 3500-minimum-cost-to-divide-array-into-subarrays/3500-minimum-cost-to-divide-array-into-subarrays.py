from collections import deque
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        k_total = k * sum(cost)

        # Deque stores lines (c, b) representing y(x) = b - c * x with strictly increasing c
        dq = deque([(0, 0)])
        pref_num = 0
        pref_cost = 0
        dp = 0

        for num, cst in zip(nums, cost):
            pref_num += num
            pref_cost += cst
            x = pref_num + k

            # Pop front lines that are no longer optimal as x increases
            while len(dq) >= 2:
                c0, b0 = dq[0]
                c1, b1 = dq[1]
                if b1 - c1 * x <= b0 - c0 * x:
                    dq.popleft()
                else:
                    break

            c0, b0 = dq[0]
            dp = pref_num * pref_cost + k_total + (b0 - c0 * x)

            # Pop back lines made redundant by (pref_cost, dp) using exact cross-products
            while len(dq) >= 2:
                c1, b1 = dq[-2]
                c2, b2 = dq[-1]
                if (dp - b2) * (c2 - c1) <= (b2 - b1) * (pref_cost - c2):
                    dq.pop()
                else:
                    break

            dq.append((pref_cost, dp))

        return dp