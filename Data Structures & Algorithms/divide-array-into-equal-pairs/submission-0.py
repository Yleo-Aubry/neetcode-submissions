class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        n=len(nums)
        if n%2 :
            return False 
        occ={}
        for num in nums :
            if num in occ :
                occ[num]+=1
            else :
                occ[num]=1
        for num in occ : 
            if occ[num]% 2:
                return False 
        return True 
            