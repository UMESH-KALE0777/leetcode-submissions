from collections import defaultdict
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # 1. Record bitmask of all indices in s for each character
        pos = defaultdict(int)
        bit = 1
        for ch in s:
            pos[ch] |= bit
            bit <<= 1

        # 2. Build bitmask of valid positions in s for each unique char in sub
        allowed_mask = {ch: pos.get(ch, 0) for ch in set(sub)}
        for old, new in mappings:
            if old in allowed_mask:
                allowed_mask[old] |= pos.get(new, 0)

        # 3. Shift-And matching across sub
        valid = allowed_mask[sub[0]]
        if not valid:
            return False

        for ch in sub[1:]:
            valid = (valid << 1) & allowed_mask[ch]
            if not valid:
                return False

        return True