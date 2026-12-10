class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        res=0
        curr=0
        while res<num:
            curr+=1
            res=curr**2
        return res==num