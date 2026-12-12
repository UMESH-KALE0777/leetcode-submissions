from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0

        for x in nums:
            val = abs(x)
            if val >= first:
                first, second = val, first
            elif val > second:
                second = val

        return first * second * 100_000