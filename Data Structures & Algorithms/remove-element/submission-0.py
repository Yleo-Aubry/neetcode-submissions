class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k=0
        p=len(nums)
        while  k<p:
            if nums[k]==val:
                p-=1
                nums[k]=nums[p]
                
            else :
                k+=1
        return p