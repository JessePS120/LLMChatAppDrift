def minPath(grid, k):
    n = len(grid)
    positions = {}
    for i in range(n):
        for j in range(n):
            positions[grid[i][j]] = (i, j)

    neighbors = {}
    for value, (i, j) in positions.items():
        adj = []
        if i > 0:
            adj.append(grid[i - 1][j])
        if i < n - 1:
            adj.append(grid[i + 1][j])
        if j > 0:
            adj.append(grid[i][j - 1])
        if j < n - 1:
            adj.append(grid[i][j + 1])
        neighbors[value] = adj

    start = min(positions)
    path = [start]

    for _ in range(k - 1):
        current = path[-1]
        path.append(min(neighbors[current]))

    return path