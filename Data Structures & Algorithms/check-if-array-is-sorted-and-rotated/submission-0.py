class Solution:
    def check(self, nums: List[int]) -> bool:
       n=len(nums)
       nums.append(nums[0])
       count=0
       for i in range (n):
            if nums[i]>nums[i+1]:
                if count==0:
                    count+=1
                else :
                    return False  
       return True 
        
