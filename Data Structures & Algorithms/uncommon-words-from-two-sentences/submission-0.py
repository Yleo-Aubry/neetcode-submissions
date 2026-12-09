from collections import Counter
class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        occ1 = dict(Counter(s1.split()))
        occ2 = dict(Counter(s2.split()))
        res=[]

        for x in occ1 :
            if occ1[x]==1 and x not in occ2 :
                res.append(x)

        for x in occ2 :
            if occ2[x]==1 and x not in occ1:
                res.append(x)
        return res
        
