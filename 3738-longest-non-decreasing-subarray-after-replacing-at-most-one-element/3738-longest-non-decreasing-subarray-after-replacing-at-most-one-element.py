from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # right[i]: length of longest non-decreasing subarray starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Case i = 0: replace nums[0] to prepend to right[1]
        ans = 1 + right[1]
        left = 1  # Length of longest non-decreasing subarray ending at i - 1

        for i in range(1, n):
            if i + 1 < n:
                if nums[i - 1] <= nums[i + 1]:
                    # Bridge the left and right runs by replacing nums[i]
                    ans = max(ans, left + 1 + right[i + 1])
                else:
                    ans = max(ans, left + 1, 1 + right[i + 1])
            else:
                ans = max(ans, left + 1)

            # Advance unmodified left run to end at index i
            if nums[i - 1] <= nums[i]:
                left += 1
                if left > ans:
                    ans = left
            else:
                left = 1

        return ans