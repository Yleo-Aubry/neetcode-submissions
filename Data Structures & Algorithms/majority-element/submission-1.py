class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d={}
        n=len(nums)
        m=int(n/2)
        for x in nums:
            if x in d:
                d[x]+=1
            else:
                d[x]=1
            if d[x]>m:
                    return x

