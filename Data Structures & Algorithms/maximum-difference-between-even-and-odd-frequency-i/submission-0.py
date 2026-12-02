class Solution:
    def maxDifference(self, s: str) -> int:
        occ={}
        for l in s:
            if l in occ:
                occ[l]+=1
            else :
                occ[l]=1
        odd=0
        even=101
        for i in occ:
            if not occ[i]%2:
                even=min(even,occ[i])
            else :
                odd=max(odd,occ[i])
        return odd-even