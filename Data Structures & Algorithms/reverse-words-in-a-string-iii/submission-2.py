class Solution:
    def reverseWords(self, s: str) -> str:
        i=j=0
        res=""
        while j<len(s):
            if s[j]!=" ":
                j+=1
            else : 
                l,r=i,j
                while l<r:
                    res+=s[r-1]
                    r-=1
                res+=" "
                i=j+1
                j+=1
        

        j=len(s)-1
        while s[j]==" ":
            j-=1
        while i<=j:
            res+=s[j]
            j-=1
        return res
