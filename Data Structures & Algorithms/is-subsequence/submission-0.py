class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        k=0
        p=0
        while p<len(t) and k<len(s):
            if t[p]==s[k]:
                k+=1
                p+=1
            else:
                p+=1
        return k==len(s)