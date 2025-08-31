ip = [
  [4,2,7,3,4],
  [7,4,6,4,7],
  [6,3,5,3,6]
]
def pacificAtlantic(heights) :
    R, C = len(heights), len(heights[0])
    pac = set()
    atl = set()

    def dfs(r, c, visited, prevheight):
        if (r == R or r < 0 or c < 0 or c == C or heights[r][c] < prevheight or (r, c) in visited):
            return
        visited.add((r, c))
        dfs(r + 1, c, visited, heights[r][c])
        dfs(r - 1, c, visited, heights[r][c])
        dfs(r, c + 1, visited, heights[r][c])
        dfs(r, c - 1, visited, heights[r][c])

    for i in range(C):
        dfs(0, i, pac, heights[0][i])  ##for pacific ocean first row
        dfs(R - 1, i, atl, heights[R - 1][i])  ##for atlantic  ocean last row
    for i in range(R):
        dfs(i, 0, pac, heights[i][0])  ##for atlantic  ocean last row
        dfs(i, C - 1, atl, heights[i][C - 1])  ##for atlantic  ocean last row

    return list(pac & atl)
print(pacificAtlantic(ip))