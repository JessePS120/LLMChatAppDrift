def minPath(grid, k):
    n = len(grid)
    positions = {}
    for i in range(n):
        for j in range(n):
            positions[grid[i][j]] = (i, j)

    def neighbors(i, j):
        result = []
        if i > 0:
            result.append(grid[i - 1][j])
        if i < n - 1:
            result.append(grid[i + 1][j])
        if j > 0:
            result.append(grid[i][j - 1])
        if j < n - 1:
            result.append(grid[i][j + 1])
        return sorted(result)

    start = min(positions)
    path = [start]

    for _ in range(k - 1):
        i, j = positions[path[-1]]
        path.append(neighbors(i, j)[0])

    return path