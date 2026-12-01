# Subtree of Another Tree

# Given the roots of two binary trees root and sub_root, return True if there
# is a node in root whose subtree has exactly the same structure and values as
# sub_root. A node's subtree includes that node and ALL of its descendants.

# Example 1:
# Input: root =   3        sub_root =  4       Output: True
#                / \                  / \
#               4   5                1   2
#              / \
#             1   2

# Example 2:
# Input: root =   3        sub_root =  4       Output: False
#                / \                  / \
#               4   5                1   2
#              / \
#             1   2
#                /
#               0

# Constraints:
# The number of nodes in root is in the range [1, 2000]
# The number of nodes in sub_root is in the range [1, 1000]
# -10^4 <= Node.val <= 10^4

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_same_tree(p: TreeNode, q: TreeNode) -> bool:
    if p is None and q is None:
        return True
    if p or q is None:
        return False
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


def is_subtree(root: TreeNode, sub_root: TreeNode) -> bool:
    if root is None:
        return False
    return is_same_tree(root, sub_root) or is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)