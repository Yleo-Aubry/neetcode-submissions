class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        seen=set()
        seen2=set()
        L=[]
        for s in arr:
            if s in seen:
                if s not in seen2:
                    L.remove(s)
                    seen2.add(s)
            else :
                seen.add(s)
                L.append(s)
        if len(L)>=k:
            return L[k-1]
        else :
            return ""