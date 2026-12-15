# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        
        if not root:
            return 0

        
        ret = 0 
        if high >= root.val >= low:
            ret += root.val
            
        ret += self.rangeSumBST(root.left, low, high)
        ret += self.rangeSumBST(root.right, low, high)

        return ret
