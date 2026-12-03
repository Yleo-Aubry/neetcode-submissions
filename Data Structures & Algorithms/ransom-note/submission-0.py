from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count=Counter(magazine)
        for w in ransomNote :
            if w not in count or count[w]==0:
                return False
            else :
                count[w]-=1
        return True 