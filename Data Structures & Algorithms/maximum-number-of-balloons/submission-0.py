class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        count={"b":0,"a":0,"l":0,"o":0,"n":0}
        for s in text :
            if s in count :
                count[s]+=1
        count["l"]=count["l"]//2
        count["o"]=count["o"]//2
        return min(count[c] for c in count)