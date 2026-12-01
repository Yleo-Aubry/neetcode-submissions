class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        n=len(nums1)
        m=len(nums2)
        L=[]
        for i in range(n):
            k=0
            p=-1
            for j in range(m):
                if nums2[j]==nums1[i]:
                    k=j
            while k<m-1:
                if nums2[k+1]>nums1[i]:
                    p=nums2[k+1]
                    k=m+1
                k+=1
            L.append(p)
        return L


                
                    
