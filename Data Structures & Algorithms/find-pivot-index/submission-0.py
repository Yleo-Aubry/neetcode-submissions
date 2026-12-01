class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        res=-1
        for i in range(len(nums)):
            if sum(nums[:i])==sum(nums[i+1:]):
                res =i
                return res
        return res
        