# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        L=[]
        def dfs(node):
            if not node :
                return L
            L.append(node.val)
            dfs(node.left)
            dfs(node.right)
            return L
        dfs(root)
        L.sort()
        res=float('inf')
        for i in range(len(L)-1):
            curr=L[i+1]-L[i]
            if curr<res:
                res=curr
        return res
