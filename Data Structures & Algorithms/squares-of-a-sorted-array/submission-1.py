class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        res=[0]*(len(nums))
        l,r=0,len(nums)-1
        k=len(nums)-1
        while k>=0:
            if nums[l]**2>nums[r]**2:
                res[k]=nums[l]**2
                l+=1
            else:
                res[k]=nums[r]**2
                r-=1
            k-=1
        return res