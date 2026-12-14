class Solution:
    def diameterOfBinaryTree(self, root):

        if root is None:
            return 0

        leftHeight = self.getHeight(root.left)
        rightHeight = self.getHeight(root.right)

        current = leftHeight + rightHeight

        leftDiameter = self.diameterOfBinaryTree(root.left)
        rightDiameter = self.diameterOfBinaryTree(root.right)

        return max(current, leftDiameter, rightDiameter)

    def getHeight(self, root):
        if root is None:
            return 0

        return 1 + max(
            self.getHeight(root.left),
            self.getHeight(root.right)
        )