class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        res=0
        usable={}
        for c in chars :
            if c in usable:
                usable[c]+=1
            else :
                usable[c]=1
        
        for word in words :
            good=True
            temp={}
            for w in word :
                if w in temp:
                    temp[w]+=1
                else : 
                    temp[w]=1
            for x in temp :
                if x not in usable or temp[x]>usable[x]:
                    good=False 
                    break
            if good :
                res+=len(word)
        return res

                    
