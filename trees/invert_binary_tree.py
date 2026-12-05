# Invert Binary Tree

# Given the root of a binary tree, invert the tree (mirror it: swap every
# node's left and right children at every level) and return its root.

# Example 1:
# Input:        4              Output:       4
#             /   \                        /   \
#            2     7                      7     2
#           / \   / \                    / \   / \
#          1   3 6   9                  9   6 3   1

# Example 2:
# Input:   2          Output:   2
#         / \                  / \
#        1   3                3   1

# Example 3:
# Input: root = None
# Output: None

# Constraints:
# The number of nodes is in the range [0, 100]
# -100 <= Node.val <= 100

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invert_tree(root: TreeNode) -> TreeNode:
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root