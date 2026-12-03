class Solution:
    def findLucky(self, arr: List[int]) -> int:
        occ={}
        for x in arr:
            if x in occ:
                occ[x]+=1
            else :
                occ[x]=1
        res=-1
        for o in occ:
            if occ[o]==o:
                res=max(o,res)
        return res