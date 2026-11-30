class Solution:
    def __init__(self):
        self.seen={0:0,1:1,2:1}
    def tribonacci(self, n: int) -> int:
        if n in self.seen:
            return self.seen[n]
        self.seen[n]=self.tribonacci(n-1)+self.tribonacci(n-2)+self.tribonacci(n-3)
        return self.seen[n]