class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        i=0
        if target<nums[0]:
            return 0
        while i<len(nums):
            if nums[i]>=target :
                break
            i+=1
        if i ==len(nums)-1: 
            if nums[i]<target :
                return len(nums)
        return i 
