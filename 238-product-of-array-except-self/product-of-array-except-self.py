class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [1] * n
        # Prefix pass: result[i] holds product of elements strictly before i
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]
        # Suffix pass: multiply by product of elements strictly after i
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
        return result