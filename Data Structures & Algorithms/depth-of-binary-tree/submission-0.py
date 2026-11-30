# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        left_height = 1 + self.maxDepth(root.left)
        right_height = 1 + self.maxDepth(root.right)

        max_depth = max(left_height, right_height)

        return max_depth


'''
if node is null
    return height

left_height = 1 + left subtree
right_height = 1 + right subtree

max_depth = max(left_height, right_height)

return max_depth

'''