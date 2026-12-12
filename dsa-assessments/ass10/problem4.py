from collections import deque


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def build_tree(preorder, inorder):
    index = {v: i for i, v in enumerate(inorder)}
    pre = iter(preorder)

    def build(lo, hi):
        if lo > hi:
            return None
        node = TreeNode(next(pre))
        mid = index[node.val]
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(inorder) - 1)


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


preorder = list(map(int, input().split()))
inorder = list(map(int, input().split()))
print(str(serialize(build_tree(preorder, inorder))).replace("None", "null").replace(" ", ""))
