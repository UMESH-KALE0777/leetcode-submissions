import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        ac = math.lcm(a, c)
        bc = math.lcm(b, c)
        abc = math.lcm(ab, c)

        low = 1
        high = min(2 * 10**9, n * min(a, b, c))

        while low < high:
            mid = (low + high) // 2
            count = (
                mid // a
                + mid // b
                + mid // c
                - mid // ab
                - mid // ac
                - mid // bc
                + mid // abc
            )
            if count >= n:
                high = mid
            else:
                low = mid + 1

        return low