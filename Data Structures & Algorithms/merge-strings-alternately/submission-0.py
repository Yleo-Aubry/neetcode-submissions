class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n,m=len(word1),len(word2)
        res=''
        i=0
        while i<m and i <n:
            res+=word1[i]
            res+=word2[i]
            i+=1
        if i <m:
            for j in range(i,m):
                res+=word2[j]
        else :
            for j in range (i,n):
                res+=word1[j]
        return res
