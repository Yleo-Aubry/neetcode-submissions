from collections import Counter
class Solution:
    def longestPalindrome(self, s: str) -> int:
        count=dict(Counter(s))
        mid=0
        res=0
        for c in count :
            if count[c]%2 and mid ==0 :
                mid =1
                count[c]-=1
                res+=count[c]
                count[c]=0
            if count [c]%2==0:
                res+=count[c]
            else :
                res+=count[c]-1

        return res+mid
            
            
            
