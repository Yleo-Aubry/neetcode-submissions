class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        i,j=0,1
        while j<len(nums):
            if nums[i]==nums[j]:
                nums[i]*=2
                nums[j]=0
            i+=1
            j+=1
        res=[]
        for num in nums :
            if num!=0 :
                res.append(num)
        for num in nums:
            if num==0:
                res.append(num)
        return res