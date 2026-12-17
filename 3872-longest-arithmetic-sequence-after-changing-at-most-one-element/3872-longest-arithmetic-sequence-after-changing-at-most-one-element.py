from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        # right[i]: length of longest unmodified arithmetic subarray starting at i
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # Case i = 0: replace nums[0] to prepend to right[1]
        ans = 1 + right[1]
        left = 1  # Length of longest unmodified arithmetic subarray ending at i - 1

        for i in range(1, n - 1):
            # One-sided extensions by replacing nums[i]
            cand = max(left + 1, 1 + right[i + 1])

            # Bridge case: nums[i] becomes the integer midpoint of its neighbors
            span = nums[i + 1] - nums[i - 1]
            if span % 2 == 0:
                d = span // 2
                l_len = left if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                r_len = right[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 1
                if l_len + 1 + r_len > cand:
                    cand = l_len + 1 + r_len

            if cand > ans:
                ans = cand

            # Advance unmodified left run to end at index i
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left += 1
            else:
                left = 2

        # Case i = n - 1: replace nums[n - 1] to append to left[n - 2]
        return max(ans, left + 1)