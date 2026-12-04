def minPath(grid, k):
    n = len(grid)
    min_val = n * n + 1
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    ni, nj = i + dx, j + dy
                    if 0 <= ni < n and 0 <= nj < n:
                        if grid[ni][nj] < min_val:
                            min_val = grid[ni][nj]
    ans = []
    for step in range(k):
        if step % 2 == 0:
            ans.append(1)
        else:
            ans.append(min_val)
    return ans