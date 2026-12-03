class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        curr=nums[0]
        res=0
        for i in range(1,len(nums)):
            if nums[i]>nums[i-1]:
                curr+=nums[i]
                res=max(curr,res)
            else :
                res=max(curr,res)
                curr=nums[i]
            
        return res

        
