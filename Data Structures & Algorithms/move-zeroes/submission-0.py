class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
       k=0
       n=len(nums)
       i=0
       while i<n-k:
        if nums[i]==0:
            for j in range (i,n-k-1):
                nums[j],nums[j+1]=nums[j+1],nums[j]
            
            k+=1
            i-=1
        i+=1


            
        
        