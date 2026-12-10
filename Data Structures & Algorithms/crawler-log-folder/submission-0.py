class Solution:
    def minOperations(self, logs: List[str]) -> int:
        res=0
        for s in logs:
            if s=="../":
                res=max(res-1,0)
            elif s[0]!=".":
                res+=1
        return res