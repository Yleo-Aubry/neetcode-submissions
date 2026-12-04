class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        #d={num : index for index,num in enumerate(nums)}
        nums.sort()
        return  nums[-1]*nums[-2]-nums[0]*nums[1]
            
            