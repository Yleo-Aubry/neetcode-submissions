class Solution:
    def clearDigits(self, s: str) -> str:
        i=0
        L=[]
        for i in range(len(s)):
            if s[i].isdigit():
                L.pop()
            else :
                L.append(s[i])
        res=""
        for x in L :
            res+=x
        return res


