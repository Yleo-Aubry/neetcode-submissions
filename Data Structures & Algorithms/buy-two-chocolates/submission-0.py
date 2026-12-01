class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        min1=1000
        min2=1000
        for i in range(len(prices)):
            if prices[i]<=min1:
                min2=min1
                min1=prices[i]
            elif prices[i]<=min2:
                min2=prices[i]
        if money-min1-min2>=0:
            return money-min1-min2
        else : 
            return money