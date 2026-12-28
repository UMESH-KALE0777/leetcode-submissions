from typing import List

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = i - v if i > v else 0
                right = i + v + 1 if i + v + 1 < n else n
                diff[left] += 1
                diff[right] -= 1

        ans = 0
        active = 0
        extra_end = -1  # Rightmost index covered by newly installed bulbs

        for i in range(n):
            active += diff[i]
            if active == 0 and i > extra_end:
                ans += 1
                extra_end = i + 2

        return ans