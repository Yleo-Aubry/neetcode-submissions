class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        n,m=len(nums1),len(nums2)
        l,r=0,0
        res=[]
        while l<n and r<m:
            if nums1[l][0]>nums2[r][0]:
                res.append(nums2[r])
                r+=1
            elif nums1[l][0]<nums2[r][0]:
                res.append(nums1[l])
                l+=1
            else : 
                res.append([nums1[l][0],nums1[l][1]+nums2[r][1]])
                l,r=l+1,r+1
        if l <n :
            for i in range (l,n):
                res.append(nums1[i])
        elif r<m:
            for i in range (r,m):
                res.append(nums2[i])
        return res


