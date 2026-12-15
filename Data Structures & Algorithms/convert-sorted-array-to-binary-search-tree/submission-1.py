class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        res=[]
        def tool(l,r):
            if l>r:
                return None 
            m=(l+r)//2
            root=TreeNode(nums[m])
            root.left=tool(l,m-1)
            root.right=tool(m+1,r)
            return root
        return tool(0,len(nums)-1)

