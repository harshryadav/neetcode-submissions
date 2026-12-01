# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0

        def helperDiameter(root: Optional[TreeNode]) -> int:
            if not root:
                return 0

            left_length = helperDiameter(root.left)
            right_length = helperDiameter(root.right)
            
            self.diameter = max(self.diameter, left_length + right_length)

            return 1 + max(left_length, right_length)

        helperDiameter(root)
        return self.diameter

       
'''
'''