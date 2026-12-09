class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        for word in words :
            l,r=0,len(word)-1
            Pal=True
            while l<r and Pal:
                if word[l]!=word[r]:
                    Pal= False
                l+=1
                r-=1
            if Pal:
                return word
        return ""

