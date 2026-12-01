class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        L=[]
        for i in range(1,len(nums)+1):
            L.append(i)
        for num in nums:
            if num in L:
                L.remove(num)
        return L