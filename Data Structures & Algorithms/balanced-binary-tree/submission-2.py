# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        def get_height(root):
            if not root:
                return 0
            
            left_height = get_height(root.left)
            if left_height == -1:
                return -1

            right_height = get_height(root.right)
            if right_height == -1:
                return -1
            
            diff = abs(left_height - right_height)
            if diff > 1:
                return -1

            return 1 + max(left_height, right_height)
        
        return get_height(root) != -1
    

'''
TC: O(h) where h is the height of the tree
SC: O(n) which is the recursive call stack 
'''

# 
#                    1
#                 /     \
#                2       2
#              /   \      
#             3     3  
#           /   \
#         4       4

#                    1
#                  /   \
#                 2     3
#                      /        
#                     4
#                    /
#                   5

#                     1
#                  /     \
#                 2        2
#               /           \
#              3             3
#             /               \
#            4                 4
# 
# 