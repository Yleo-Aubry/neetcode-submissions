class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        n=len(s)
        while s[n-1]==" ":
            n-=1
        i=n
        while s[i-1]!=" " and i>=1:
            i-=1
        return n-i

            