class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        mapping={}
        n=len(s)
        res=""
        used=set()
        for i in range(n):
            if s[i] not in mapping :
                if t[i] in used :
                    return False 
                mapping[s[i]]=t[i]
                used.add(t[i])
            res+=mapping[s[i]]
        return res==t