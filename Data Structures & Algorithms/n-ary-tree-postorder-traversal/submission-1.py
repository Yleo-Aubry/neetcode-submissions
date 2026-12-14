"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        res=[]
        def ds(node):
            if not node :
                return 
            for child in node.children:
                ds(child)
            res.append(node.val)
        ds(root)
        return res