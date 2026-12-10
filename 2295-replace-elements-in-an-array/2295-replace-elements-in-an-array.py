from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {val: idx for idx, val in enumerate(nums)}

        for old, new in operations:
            idx = pos.pop(old)
            nums[idx] = new
            pos[new] = idx

        return nums