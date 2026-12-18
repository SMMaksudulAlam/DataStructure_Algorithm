# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def printTree(self, root: TreeNode | None) -> list[list[str]]:


        def get_h(root):
            if(root == None):
                return 0
            
            left_h = get_h(root.left)
            right_h = get_h(root.right)

            return 1 + max(left_h, right_h)

        row = get_h(root)
        col = 2**row - 1
        ans = [[""]*col for _ in range(row)]


        def traverse(root, row, left, right):
            if(root == None):
                return
            
            mid = (left + right) // 2
            ans[row][mid] = str(root.val)

            traverse(root.left, row+1, left, mid)
            traverse(root.right, row+1, mid+1, right)
            return
        

        traverse(root, 0, 0, col)
        return ans

        #TC --> O(n)