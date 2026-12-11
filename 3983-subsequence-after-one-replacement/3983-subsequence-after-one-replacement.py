class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        if m > len(t):
            return False

        dp0 = 0  # Longest prefix of s matched with 0 replacements
        dp1 = 0  # Longest prefix of s matched with at most 1 replacement

        for ch in t:
            # Advance dp1 using either a direct match or spending the 1 replacement from dp0
            if dp0 == dp1 or s[dp1] == ch:
                dp1 += 1
                if dp1 == m:
                    return True

            if s[dp0] == ch:
                dp0 += 1

        return False