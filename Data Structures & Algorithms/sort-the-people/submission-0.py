class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        res=[0]*len(names)
        sor=heights.copy()
        sor.sort(reverse=True)
        for i in range (len(names)):
            j=0
            while sor[j]!=heights[i]:
                j+=1
            res[j]=names[i]
        return res