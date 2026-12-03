import numpy as np

def part_1(input_data: str):
    """Return first solution of puzzle."""
    if input_data == "": return ""

    grid = input_data.splitlines()

    rows  = len(grid)
    cols  = len(grid[0])
    max_k = min(rows, cols)

    count = 0
    for k in range(2, max_k+1):
        d = k - 1

        for r in range(rows - d):
            for c in range(cols - d):
                corners = (
                    grid[r][c],
                    grid[r][c+d],
                    grid[r+d][c],
                    grid[r+d][c+d],
                )
                if corners.count('#') == 4:
                    count += 1

    return count


def part_2(input_data: str):
    """Return second solution of puzzle."""
    if input_data == "": return ""
    grid = input_data.splitlines()
    grid = [list(line) for line in grid]
    grid = np.array(grid)

    g = grid == "#"
    rows, cols = g.shape

    def corner(i, j, s):
        return g[i : rows-s+i, j : cols-s+j]

    count = 0
    for s in range(1, min(rows, cols)):
        for a in range(1, s + 1):
            b = s - a
            top    = corner(0, a, s)
            right  = corner(a, s, s)
            bottom = corner(s, b, s)
            left   = corner(b, 0, s)
            count += (top & right & bottom & left).sum()

    return count