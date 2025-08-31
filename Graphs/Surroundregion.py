from  collections import  deque
grid =  [
  ["X","X","X","X"],
  ["X","O","O","X"],
  ["X","O","O","O"],
  ["X","X","X","O"]
]


def solve( board ) :
    row, cols = len(board), len(board[0])
    visited = set()
    def dfs(i, j):
        q = deque()
        q.append((i,j))
        board[i][j] = "T"
        visited.add((i,j))
        direction = [(1,0),(0,1),(-1,0),(0,-1)]
        while q:
            a = q.popleft()
            k,l = a
            for di,dr in direction:
                nk, nl = k + di , l + dr
                if 0 <= nk < row and 0 <= nl < cols and (nk, nl) not in visited and board[nk][nl] == "O":
                    board[nk][nl] = "T"
                    q.append((nk,nl))
                    visited.add((nk,nl))

    for i in range(row):
        if board[i][0] == "O" and (i, 0) not in visited :
            dfs(i, 0)
        if board[i][cols - 1] == "O" and (i, cols - 1) not in visited :
            dfs(i, cols - 1)
    for i in range(cols):
        if board[0][i] == "O" and (0, i) not in visited :
            dfs(0, i)
        if board[row - 1][i] == "O" and (row - 1, i) not in visited :
            dfs(row - 1, i)
    print(board)
    for i in range(row):
        for j in range(cols):
            if board[i][j] == "T":
                board[i][j] = "O"
            else:
                board[i][j] = "X"
    print(board)
solve(grid)

