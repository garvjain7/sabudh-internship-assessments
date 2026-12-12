from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def generate_trees(lo, hi, memo):
    if lo > hi:
        return [None]
    if (lo, hi) in memo:
        return memo[(lo, hi)]
    trees = []
    for root in range(lo, hi + 1):
        for left in generate_trees(lo, root - 1, memo):
            for right in generate_trees(root + 1, hi, memo):
                trees.append(TreeNode(root, left, right))
    memo[(lo, hi)] = trees
    return trees


def serialize(root):
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            out.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            out.append(None)
    while out and out[-1] is None:
        out.pop()
    return out


n = int(input())
result = [serialize(t) for t in generate_trees(1, n, {})]
print(str(result).replace("None", "null").replace(" ", ""))
