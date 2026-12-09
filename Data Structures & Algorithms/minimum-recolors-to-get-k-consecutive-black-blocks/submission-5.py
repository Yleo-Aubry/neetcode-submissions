class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        res=0
        for i in range(k):
            if blocks[i]=="W":
                res+=1
        l,r=0,k-1
        curr=res
        while r<len(blocks)-1:
            if blocks[l]=="W" and blocks[r+1]=="B" :
                curr=max(0,curr-1)
                res=min(res,curr)
            if blocks[l]=="B" and blocks[r+1]=="W":
                curr+=1
                res=min(res,curr)
            l+=1
            r+=1
        return res
                