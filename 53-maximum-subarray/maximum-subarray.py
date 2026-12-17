class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum=nums[0]
        current_sum=nums[0]
        for i in range(1,len(nums)):
            current_sum=max(current_sum+nums[i],nums[i])
            if current_sum>max_sum:
                max_sum=max(current_sum,max_sum)
        return max_sum