class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        res1=""
        res2=""
        for word in word1:
            for w in word :
                res1+=w
        for word in word2:
            for w in word:
                res2+=w
        return res1==res2
