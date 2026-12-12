from collections import deque


def reachable(heights, starts):
    m, n = len(heights), len(heights[0])
    seen = set(starts)
    queue = deque(starts)
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen and heights[nr][nc] >= heights[r][c]:
                seen.add((nr, nc))
                queue.append((nr, nc))
    return seen


def pacific_atlantic(heights):
    m, n = len(heights), len(heights[0])
    pacific = [(r, 0) for r in range(m)] + [(0, c) for c in range(1, n)]
    atlantic = [(r, n - 1) for r in range(m)] + [(m - 1, c) for c in range(n - 1)]
    both = reachable(heights, pacific) & reachable(heights, atlantic)
    return [list(cell) for cell in sorted(both)]


m = int(input())
heights = [list(map(int, input().split())) for _ in range(m)]
print(str(pacific_atlantic(heights)).replace(" ", ""))