# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return (True, 0)
            
            leftBalanced, leftHeight = dfs(node.left)
            rightBalanced, rightHeight = dfs(node.right)

            if not leftBalanced or not rightBalanced:
                return (False, 0)

            # check for height balance
            if abs(leftHeight - rightHeight) > 1:
                # trigger false balance condition
                return (False, 0)

            return (True, 1 + max(leftHeight, rightHeight))

        balanced, height = dfs(root)

        return balanced 