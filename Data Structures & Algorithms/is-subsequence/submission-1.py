class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n,m=len(s),len(t)
        k=0
        p=0
        while p<m and k<n:
            if t[p]==s[k]:
                k+=1
                p+=1
            else:
                p+=1
        return k==n