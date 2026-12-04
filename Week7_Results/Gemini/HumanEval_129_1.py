def minPath(grid, k):
    n = len(grid)
    val = n * n + 1
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                if i != 0:
                    val = min(val, grid[i - 1][j])
                if j != 0:
                    val = min(val, grid[i][j - 1])
                if i != n - 1:
                    val = min(val, grid[i + 1][j])
                if j != n - 1:
                    val = min(val, grid[i][j + 1])
    ans = []
    for i in range(k):
        if i % 2 == 0:
            ans.append(1)
        else:
            ans.append(val)
    return ans