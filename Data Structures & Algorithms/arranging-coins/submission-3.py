class Solution:
    def arrangeCoins(self, n: int) -> int:
        need=1
        res=0
        while n>=need:
            res+=1
            n-=res
            need+=1
        return res