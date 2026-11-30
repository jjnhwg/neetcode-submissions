# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        '''
        we can recursivley traverse thorugh each node in the tree and compare each 
        node of the binary tree together.
        
        '''

        if not p and not q:
            return True
        elif not p or not q:
            return False
        elif p.val != q.val:
            return False
        else:
            return (self.isSameTree(p.left, q.left)) and (self.isSameTree(p.right, q.right))

         
        