from collections import Counter
class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        occ = dict(sorted(Counter(nums).items(), key=lambda x: (-x[1], x[0]), reverse=True))
        res=[]
        for x in occ:
            for _ in range(occ[x]):
                res.append(x)
        return res