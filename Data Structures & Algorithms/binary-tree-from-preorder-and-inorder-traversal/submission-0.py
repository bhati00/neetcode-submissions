from collections import Counter
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idxmap = {val: i for i, val in enumerate(inorder)}

        def build(idx, left, right):
            if right < left:
                return None
            node = TreeNode(preorder[idx])
            rootidx = idxmap[preorder[idx]]
            leftcount = rootidx - left
            node.left = build(idx+1, left, rootidx - 1)
            node.right = build(idx + leftcount + 1, rootidx + 1, right)
            return node
        return build(0, 0 , len(inorder)-1)
            
