class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        res=0
        obj=tickets[k]
        for x,y in enumerate (tickets) :
            if x<k :
                res+=min(y,obj)
            elif  x>k :
                res+=min(y,obj-1)
        return res+obj
