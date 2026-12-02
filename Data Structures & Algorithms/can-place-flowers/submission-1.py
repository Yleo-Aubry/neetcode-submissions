class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        if n==0:
            return True
        count=0
        k=len(flowerbed)
        for i in range(k):
            if flowerbed[max(0,i-1)]==flowerbed[i]==flowerbed[min(i+1,k-1)]==0:
                flowerbed[i]=1
                count+=1
                if count==n:
                    return True
        return False
        

