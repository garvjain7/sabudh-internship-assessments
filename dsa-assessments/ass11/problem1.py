from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.neighbors = []


def build_graph(adj):
    nodes = [Node(i + 1) for i in range(len(adj))]
    for node, nbrs in zip(nodes, adj):
        node.neighbors = [nodes[v - 1] for v in nbrs]
    return nodes[0] if nodes else None


def clone_graph(node):
    if not node:
        return None
    copies = {node: Node(node.val)}
    queue = deque([node])
    while queue:
        cur = queue.popleft()
        for nbr in cur.neighbors:
            if nbr not in copies:
                copies[nbr] = Node(nbr.val)
                queue.append(nbr)
            copies[cur].neighbors.append(copies[nbr])
    return copies[node]


def to_adj_list(node):
    if not node:
        return []
    seen = {node.val: node}
    queue = deque([node])
    while queue:
        cur = queue.popleft()
        for nbr in cur.neighbors:
            if nbr.val not in seen:
                seen[nbr.val] = nbr
                queue.append(nbr)
    return [[nbr.val for nbr in seen[v].neighbors] for v in sorted(seen)]


n = int(input())
adj = [list(map(int, input().split())) for _ in range(n)]
print(str(to_adj_list(clone_graph(build_graph(adj)))).replace(" ", ""))