class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        if len(nums) ==0 or len(nums)==1:
            return len(nums)
        incr=0
        temp=1
        l,r=0,1
        while r<len(nums):
            if nums[r]>nums[l]:
                temp+=1
                l+=1
            else:
                temp=1
                l=r
            incr=max(incr,temp)
            r+=1
        decr=0
        temp=1
        l,r=0,1
        while r<len(nums):
            if nums[r]<nums[l]:
                temp+=1
                l+=1
            else:
                temp=1
                l=r
            decr=max(decr,temp)
            r+=1
        return max(decr,incr)
        