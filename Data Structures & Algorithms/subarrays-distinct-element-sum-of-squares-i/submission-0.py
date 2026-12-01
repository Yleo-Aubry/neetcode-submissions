class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n=len(nums)
        S=0
        for i in range(n):
            for j in range(i,n):
                temp=set()
                count=0
                for x in nums[i:j+1]:
                    if x not in temp:
                        temp.add(x)
                        count+=1
                S+=count**2
        return S