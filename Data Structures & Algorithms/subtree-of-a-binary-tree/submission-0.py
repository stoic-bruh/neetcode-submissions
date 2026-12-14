# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def same(root,subRoot):
            if root is None and subRoot is None:
                return True
            if root is None or subRoot is None:
                return False
            if root.val != subRoot.val:
                return False
            return (same(root.left,subRoot.left) and same(root.right,subRoot.right))
        def search(root, target):
            if root is None:
                return False

            if root.val == target.val:
                if same(root,target):
                    return True

            return (search(root.left, target) or
                    search(root.right, target))
        return search(root,subRoot)
        
        