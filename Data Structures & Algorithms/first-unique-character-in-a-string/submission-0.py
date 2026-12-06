from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        occ=dict(Counter(s))
        for i in range (len(s)):
            if occ[s[i]]==1:
                return i
        return -1