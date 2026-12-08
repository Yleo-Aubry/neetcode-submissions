class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        a0=[]
        a1=[]
        seen1=set(nums2)
        seen2=set()
        for num in nums1:
            if num not in seen1:
                seen2.add(num)

        while seen2:
            x=seen2.pop()
            a0.append(x)
        
        seen1=set(nums1)
        seen2=set()
        for num in nums2:
            if num not in seen1:
                seen2.add(num)
        while seen2:
            x=seen2.pop()
            a1.append(x)
        return [a0,a1]

        