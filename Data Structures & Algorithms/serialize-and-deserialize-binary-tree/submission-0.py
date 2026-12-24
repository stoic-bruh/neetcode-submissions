# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        queue = deque([root])
        res = []
        while queue:
            a = queue.popleft()
            if a is not None:
                res.append(a.val)
                queue.append(a.left)
                queue.append(a.right)
            else:
                res.append("null")
        while res and res[-1]=="null":
            res.pop(-1)
        return ",".join(map(str,res))

        
    # Decodes your encoded data to tree.
    def deserialize(self, data):
        if not data:
            return None

        values = data.split(",")

        root = TreeNode(int(values[0]))
        queue = deque([root])

        i = 1

        while queue and i < len(values):
            parent = queue.popleft()

            # Left child
            if values[i] != "null":
                parent.left = TreeNode(int(values[i]))
                queue.append(parent.left)

            i += 1

            # Right child
            if i < len(values) and values[i] != "null":
                parent.right = TreeNode(int(values[i]))
                queue.append(parent.right)

            i += 1

        return root


