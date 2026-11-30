class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        curr=0
        res=0
        for i in range (len(nums)):
            if nums[i]!=1:
                res=max(res,curr)
                curr=0
            else:
                curr+=1
        return max(res,curr)