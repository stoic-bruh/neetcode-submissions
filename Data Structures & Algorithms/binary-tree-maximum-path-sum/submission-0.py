# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxc = float('-inf')
        def contribution(root):
            nonlocal maxc
            if root is None:
                return 0
            l = max(0,contribution(root.left))
            r = max(0,contribution(root.right))
            maxc = max(maxc,root.val + l + r)
            maxp = root.val + max(l,r)
            return maxp
        contribution(root)
        return maxc
            