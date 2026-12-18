class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s=set(nums)
        max_count=1
        if not nums:
            return 0
        for nums in s:
            num=nums
            count=1
            if num-1 not in s:
                while num+1 in s:
                    count+=1
                    num+=1
            max_count=max(max_count,count)
        return max_count
                