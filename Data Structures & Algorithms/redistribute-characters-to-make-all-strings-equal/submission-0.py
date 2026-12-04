import string 
class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        n=len(words)
        letter = dict.fromkeys(string.ascii_lowercase, 0)
        for word in words:
            for w in word :
                letter[w]+=1
        for l in letter :
            if letter[l]%n :
                return False
        return True 

