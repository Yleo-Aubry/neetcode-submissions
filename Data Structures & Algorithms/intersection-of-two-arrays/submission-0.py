class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        seen1=set(nums1)
        used=set()
        res=[]
        for num in nums2:
            if num in seen1 and num not in used :
                res.append(num)
                used.add(num)
        return res
