from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_extrema(is_max: bool) -> int:
            total = 0
            stack = []  # Stores indices in monotonic order

            for right in range(n + 1):
                while stack and (
                    right == n
                    or (nums[stack[-1]] < nums[right] if is_max else nums[stack[-1]] > nums[right])
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(right)

            return total

        return sum_extrema(True) - sum_extrema(False)