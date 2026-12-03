# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""

        vals = []
        stack = [root]

        while stack:
            node = stack.pop()
            if node:
                vals.append(str(node.val))

                stack.append(node.right)
                stack.append(node.left)
            else:
                vals.append("#")
        
        return ",".join(vals)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        
        vals = iter(data.split(","))

        def build():
            val = next(vals)
            if val == "#":
                return None
            
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node

        return build()

