def minPath(grid, k):
    n = len(grid)
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    best = None
    for i in range(n):
        for j in range(n):
            cur = [grid[i][j]]
            cells = [(i, j)]
            for _ in range(k - 1):
                ci, cj = cells[-1]
                nxt = None
                for di, dj in dirs:
                    ni, nj = ci + di, cj + dj
                    if 0 <= ni < n and 0 <= nj < n:
                        if nxt is None or grid[ni][nj] < grid[nxt[0]][nxt[1]]:
                            nxt = (ni, nj)
                cells.append(nxt)
                cur.append(grid[nxt[0]][nxt[1]])
            if best is None or cur < best:
                best = cur
    return best