def minPath(grid, k):
    n = len(grid)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    best = None
    for si in range(n):
        for sj in range(n):
            dp = [[None] * n for _ in range(n)]
            dp[si][sj] = [grid[si][sj]]
            frontier = [(si, sj)]
            for _ in range(k - 1):
                nxt = {}
                for i, j in frontier:
                    cur = dp[i][j]
                    for di, dj in moves:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < n and 0 <= nj < n:
                            cand = cur + [grid[ni][nj]]
                            if (ni, nj) not in nxt or cand < nxt[(ni, nj)]:
                                nxt[(ni, nj)] = cand
                frontier = list(nxt.keys())
                dp = [[None] * n for _ in range(n)]
                for (i, j), path in nxt.items():
                    dp[i][j] = path
            for i, j in frontier:
                if best is None or dp[i][j] < best:
                    best = dp[i][j]
    return best