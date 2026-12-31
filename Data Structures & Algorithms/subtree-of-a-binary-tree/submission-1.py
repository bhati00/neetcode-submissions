# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(node, result):
            if not node:
                result.append("#")
                return 
            result.append(str(node.val))
            left = dfs(node.left,result)
            right = dfs(node.right, result)
            
            return result
        parent, child = [], []
        dfs(root,parent)
        dfs(subRoot,child)
        right = 0
        while right < len(parent):
            if right >= len(child)-1:
                if parent[right-len(child)+1:right+1] == child:
                    return True
            right += 1
        return False

