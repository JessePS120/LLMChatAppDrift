def minPath(grid, k):
    n = len(grid)
    positions = {grid[i][j]: (i, j) for i in range(n) for j in range(n)}

    min_value = min(grid[i][j] for i in range(n) for j in range(n))
    r, c = positions[min_value]
    path = [min_value]

    neighbors = {}
    for i in range(n):
        for j in range(n):
            neighbors[(i, j)] = [
                (ni, nj)
                for ni, nj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1))
                if 0 <= ni < n and 0 <= nj < n
            ]

    for _ in range(k - 1):
        r, c = min(
            neighbors[(r, c)],
            key=lambda pos: grid[pos[0]][pos[1]]
        )
        path.append(grid[r][c])

    return path