class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n=len(grid)
        s=0
        gauss_sum=n**2 *(n**2 +1)/2
        seen=set()
        for i in range(n):
            for j in range(n):
                s+=grid[i][j]
                seen.add(grid[i][j])
        for i in range(1,n**2+1):
            if i not in seen:
                return [int(s-gauss_sum+i),i]