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

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
            

'''
TC: O(min(n, m)) where we visit every node in the smaller tree in the worst case
SC: O(min(n,m)) driven by the recursion stack depth, which is O(log(min(n,m))) for balanced trees and O(min(n,m)) for skewed trees (i.e., linked list like tree)
'''

        