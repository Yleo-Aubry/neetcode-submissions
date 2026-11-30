class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n=len(nums)
        for k in range (n):
            nums.append(nums[k])
        return nums