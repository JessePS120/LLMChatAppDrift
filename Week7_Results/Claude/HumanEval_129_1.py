def minPath(grid, k):
    n = len(grid)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def neighbors(r, c):
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                yield nr, nc

    best = None
    for i in range(n):
        for j in range(n):
            dp = [[None] * n for _ in range(n)]
            for r in range(n):
                for c in range(n):
                    dp[r][c] = [grid[r][c]]
            for step in range(1, k):
                ndp = [[None] * n for _ in range(n)]
                for r in range(n):
                    for c in range(n):
                        candidates = [dp[nr][nc] for nr, nc in neighbors(r, c) if dp[nr][nc] is not None]
                        ndp[r][c] = [grid[r][c]] + min(candidates) if candidates else None
                dp = ndp
            start_path = dp[i][j]
            if start_path is not None and (best is None or start_path < best):
                best = start_path
    return best