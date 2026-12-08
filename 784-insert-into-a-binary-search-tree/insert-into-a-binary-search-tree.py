# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if(not root):
            root = TreeNode(val)
            return root

        def insertNode(root, val):
            if(val < root.val):
                if(root.left != None):
                    return insertNode(root.left, val)
                root.left = TreeNode(val)
            else:
                if(root.right!= None):
                    return insertNode(root.right, val)
                root.right = TreeNode(val)
            return
        
        insertNode(root, val)
        return root


