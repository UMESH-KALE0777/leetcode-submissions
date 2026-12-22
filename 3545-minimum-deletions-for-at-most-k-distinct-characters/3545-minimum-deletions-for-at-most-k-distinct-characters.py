from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = Counter(s)
        if len(counts) <= k:
            return 0

        freqs = sorted(counts.values())
        return sum(freqs[: len(freqs) - k])