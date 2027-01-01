from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # "#" marks a missing child, so the preorder sequence uniquely describes the tree
        def serialize(node, tokens):
            if not node:
                tokens.append("#")
                return
            tokens.append(str(node.val))
            serialize(node.left, tokens)
            serialize(node.right, tokens)

        def kmp_contains(text, pattern):
            m = len(pattern)
            # lps[i]: length of the longest proper prefix of pattern[:i+1] that is also a suffix
            lps = [0] * m
            length = 0
            for i in range(1, m):
                while length and pattern[i] != pattern[length]:
                    length = lps[length - 1]
                if pattern[i] == pattern[length]:
                    length += 1
                lps[i] = length

            j = 0
            for token in text:
                while j and token != pattern[j]:
                    j = lps[j - 1]
                if token == pattern[j]:
                    j += 1
                if j == m:
                    return True
            return False

        parent, child = [], []
        serialize(root, parent)
        serialize(subRoot, child)
        return kmp_contains(parent, child)