class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        curr=nums[0]
        n=len(nums)
        i=1
        k=0
        while i<n-k:
            if nums[i]!=curr:
                curr=nums[i]
                i+=1
            else :
                del nums[i]
                k+=1
        return n-k