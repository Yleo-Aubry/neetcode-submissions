class Solution:
    def arraySign(self, nums: List[int]) -> int:
        out=1
        temp=-1
        for num in nums :
            if num==0:
                return 0
            if num<0:
                out,temp=temp,out
        return out