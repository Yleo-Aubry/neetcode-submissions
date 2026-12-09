class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s1=""
        t1=""
        for x in s:
            if x=="#":
                if s1:
                    s1=s1[:-1]
            else :
                s1+=x
        for x in t:
            if x=="#":
                if t1:
                    t1=t1[:-1]
            else :
                t1+=x
        return s1==t1
        
