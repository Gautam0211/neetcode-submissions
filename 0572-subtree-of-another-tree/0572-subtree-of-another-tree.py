# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if not subRoot:
            return True
        if not root:
            return False 
        if self.sametree(root,subRoot):
            return True
        return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)    

    def sametree(self,root,subRoot):
        if not root and not subRoot:
            return True
        if not root or not subRoot or root.val!=subRoot.val:
            return False
        return self.sametree(root.left,subRoot.left) and self.sametree(root.right, subRoot.right)