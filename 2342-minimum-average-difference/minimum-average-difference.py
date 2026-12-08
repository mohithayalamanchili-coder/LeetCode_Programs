class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        ans = float('inf')
        index = 0
        n = len(nums)

        for i in range(n):
            left += nums[i]
            right = total - left

            left_avg = left // (i + 1)
            right_avg = right // (n - i - 1) if i != n - 1 else 0

            diff = abs(left_avg - right_avg)

            if diff < ans:
                ans = diff
                index = i

        return index
