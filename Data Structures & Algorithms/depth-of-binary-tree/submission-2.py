# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        ret = 0
        def dfs(root, num):
            nonlocal ret
            if not root:
                ret = max(num, ret)
                return 
            dfs(root.left, num+1)
            dfs(root.right, num+1)
        dfs(root, 0)
        return ret


