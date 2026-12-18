class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        result=[]
        s=set(nums)
        d={}
        for i in range(1,len(nums)+1):
            if i in s:
                pass
            else:
                result.append(i)
        return result
