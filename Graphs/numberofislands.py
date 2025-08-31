from collections import deque
ip = [["1","1","1","1","0"],["1","1","0","1","0"],["1","1","0","0","0"],["0","0","0","0","0"]]

def noi(arr = ip):
    def bfs(i, j):
        direction = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        q = deque([(i,j)])
        visited.add((i, j))
        while q:
            k, l = q.popleft()
            for di,dr in direction:

                nk, nl = k + di, l + dr

                if 0 <= nk < row and 0 <= nl < cols and arr[nk][nl] == "1" and (nk, nl) not in visited:
                    q.append((nk,nl))
                    visited.add((nk, nl))

    row, cols = len(arr), len(arr[0])
    islands = 0
    visited = set()
    for i in range(row):
        for j in range(cols):
            if arr[i][j] == "1" and (i,j) not in visited:

                bfs(i,j)
                islands += 1
    return islands
print(noi())



