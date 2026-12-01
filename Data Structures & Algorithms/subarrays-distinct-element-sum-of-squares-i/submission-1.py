class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n=len(nums)
        S=0
        for i in range(n):
            temp=set()
            for j in range(i,n):
                temp.add(nums[j])
                S+=len(temp)**2
        return S