# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # does one node exist?
        if (not p and q) or (p and not q):
            return False
        
        # are both nodes null?
        if not p and not q:
            return True
        
        if p.val != q.val:
            return False

        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)

        return left and right
            

'''

what happens if there is no node?



at each node check the value of p and q, if they are not the same we return False otherwise we traverse to the next node in the tree



'''

        