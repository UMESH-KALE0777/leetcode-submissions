from typing import List

class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        mask = 0
        for b in bulbs:
            mask ^= 1 << b

        res = []
        while mask:
            lsb = mask & -mask
            res.append(lsb.bit_length() - 1)
            mask ^= lsb

        return res