class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        n=len(nums)
        gauss_sum=n*(n+1)/2
        square_sum=n*(n+1)*(2*n+1)/6
        curr_sum=0
        curr_square=0
        for num in nums:
            curr_sum+=num
            curr_square+=num**2
            first=0.5*((curr_square-square_sum)/(curr_sum-gauss_sum)+(curr_sum-gauss_sum))
            second=-(curr_sum-gauss_sum)+first
        return [int(first),int(second)]