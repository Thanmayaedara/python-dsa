# Same Tree

# Given the roots of two binary trees p and q, return True if they are the
# same tree: structurally identical, with the same value at every node.

# Example 1:
# Input:   1         1         Output: True
#         / \       / \
#        2   3     2   3

# Example 2:
# Input:   1         1         Output: False
#         /           \
#        2             2

# Example 3:
# Input:   1         1         Output: False
#         / \       / \
#        2   1     1   2

# Constraints:
# The number of nodes in both trees is in the range [0, 100]
# -10^4 <= Node.val <= 10^4

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_same_tree(p: TreeNode, q: TreeNode) -> bool:
    if p is None and q is None:
        return True
    if p is None and q is not None:
        return False
    if p is not None and q is None:
        return False
    return p.val == q.val and is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)