class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        res=True 
        for s in range(len(sentence)):
            if sentence[s]==" " and sentence[s-1]!=sentence[s+1]:
                return False
        return res and sentence[-1]==sentence[0]


