class Solution:
    def specialArray(self, nums: List[int]) -> int:
        dico = dict.fromkeys(range(0, 101), 0)
        for num in nums :
            for i in range(0,min(num+1,101)):
                dico[i]+=1
        for x in dico :
            if dico[x]==x:
                return x
        return -1
