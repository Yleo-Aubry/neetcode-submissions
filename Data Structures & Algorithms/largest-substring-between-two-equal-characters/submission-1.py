from collections import Counter
class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        occ=dict(Counter(s))
        res=-1
        for j in range (len(s)-1,-1,-1):
            if occ[s[j]]>1:
                i=0
                while s[i]!=s[j]:
                    i+=1
                res=max(res,j-i-1)
                occ[s[j]]=0
        return res 
