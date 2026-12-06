from collections import Counter
class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        n=len(words)
        occ=dict(Counter(words[0]))
        for i in range(1,n):
            temp=dict(Counter(words[i]))
            for x in occ :
                if x not in temp:
                    occ[x]=0
                else :
                    occ[x]=min(occ[x],temp[x])
        res=[]
        for y in occ :
            if occ[y]!=0:
                for _ in range(occ[y]):
                    res.append(y)
        return res
