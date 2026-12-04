class Solution:
    def maxScore(self, s: str) -> int:
        n=len(s)
        res=0
        for i in range(n-1):
            curr=i+1-sum(map(int,s[:i+1]))+sum(map(int,s[i+1:]))
            res=max(res,curr)
        return res
