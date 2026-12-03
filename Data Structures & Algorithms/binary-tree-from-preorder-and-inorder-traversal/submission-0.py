# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:
            return None
        
        root = TreeNode(preorder[0])
        stack = [root]
        in_idx = 0

        for val in preorder[1:]:
            node = TreeNode(val)
            parent = stack[-1]

            if parent.val != inorder[in_idx]:
                parent.left = node 
            else:
                while stack and stack[-1].val == inorder[in_idx]:
                    parent = stack.pop()
                    in_idx += 1
                parent.right = node
            
            stack.append(node)
        
        return root
        