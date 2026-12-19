# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def inord(root):
            res = []
            def dfs(root):
                if root is None or len(res)==k:
                    return 
                
                dfs(root.left)
                if len(res)<k:
                    res.append(root.val)
                else:
                    return
                dfs(root.right)
            dfs(root)
            return res
        
        resi = inord(root)

        return resi[k-1]

        