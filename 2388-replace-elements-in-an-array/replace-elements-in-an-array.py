class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp = {}
        for i in range(len(nums)):
            mp[nums[i]] = i
        for a, b in operations:
            idx = mp[a]
            nums[idx] = b
            mp[b] = idx
            del mp[a]
        return nums
