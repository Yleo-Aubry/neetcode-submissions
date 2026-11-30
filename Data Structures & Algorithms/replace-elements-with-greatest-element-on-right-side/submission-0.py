class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        temp=0
        for k in range (len(arr)-2,-1,-1):
            m=max(temp,arr[k+1])
            temp=arr[k]
            arr[k]=m
        arr[-1]=-1
        return arr