class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        temp=[]
        for num in nums:
            if not num%2:
                temp.append(num)
        for num in nums :
            if num%2:
                temp.append(num)
        return temp
        