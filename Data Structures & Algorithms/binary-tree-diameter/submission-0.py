# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def helperDiameter(root: Optional[TreeNode]) -> int:
            nonlocal diameter
            if not root:
                return 0

            # print(f'At root={root.val}')
            left_length = helperDiameter(root.left)
            # print(f'left_length={left_length}')
            right_length = helperDiameter(root.right)
            # print(f'right_length={right_length}')
            
            diameter = max(diameter, left_length + right_length)
            # print(f'diameter={diameter}')
            # print("**********************************")

            return 1 + max(left_length, right_length)

        helperDiameter(root)
        # print(f'Final diameter={diameter}')
        return diameter
'''
we can measure the diameter by getting the as the longest distance between the left most node and the right most node

if not root
    return 0

left_length = diameterOfBinaryTree(root.left)
right_length = diameterOfBinaryTree(root.right)
 
curr_diameter = left_length + right_length)

best_diameter = max(curr_diameter, best_diameter)

return best_diameter






if not root
    return 0

left_length = diameterOfBinaryTree(root.left)
right_length = diameterOfBinaryTree(root.right)
 
curr_diameter = left_length + right_length

best_diameter = 1+max(curr_diameter, best_diameter)

return best_diameter




if not root:
    return 0

left_length = diameterOfBinaryTree(root.left)
right_length = diameterOfBinaryTree(root.right)

diameter = max(diameter, left_length + right_length)

return 1 + max(left_length, right_length)


'''