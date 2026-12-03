class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        mapping={}
        temp=0
        l=0
        n=len(s)
        mapped1=set()
        mapped2 = set()
        for p in pattern:
            if temp>=n:
                return False 
            while temp<n and s[temp]!=" ":
                temp+=1
            word=s[l:temp]
            if p in mapped1 :
                if mapping[p]!=word :
                    return False 
            else : 
                if word in mapped2:
                    return False 
                else :
                    mapping[p]=word
                    mapped1.add(p)
                    mapped2.add(word)

            l=temp+1
            temp+=1
        return temp>=n

            
            
