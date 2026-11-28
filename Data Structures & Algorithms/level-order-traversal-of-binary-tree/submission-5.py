# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        depth = 0

        if not root:
            return res
        
        queue = deque([(root, depth)])

        while queue:
            node, nodeDepth = queue.popleft()

            if len(res) <=nodeDepth:
                res.append([])
            res[nodeDepth].append(node.val)

            if node.left:
                queue.append((node.left, nodeDepth + 1))
            if node.right:
                queue.append((node.right, nodeDepth + 1))
        
        return res