class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        usable=set()
        res=0
        for a in allowed:
            usable.add(a)
        for word in words :
            consistent=True
            for w in word :
                if w not in usable :
                    consistent=False 
                    break
            if consistent:
                res+=1
        return res
