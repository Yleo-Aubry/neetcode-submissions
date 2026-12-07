from collections import Counter
class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        res=[]
        occ=dict(Counter(arr1))
        for x in arr2:
            for _ in range(occ[x]):
                res.append(x)
            del occ[x]
        occ=dict(sorted(occ.items()))
        for x in occ:
            for _ in range(occ[x]):
                res.append(x)
        return res
        
        
                    
        