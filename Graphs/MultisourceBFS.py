from collections import  deque
grid = [[1,0,0],[0,0,0],[0,0,0]]
if len(grid) == 0:
    print (0)
maxdist = 0
visited = set()
q = deque()
r,c = len(grid), len(grid[0])
for i in range(r):
    for j in range(c):
        if grid[i][j] == 1:
            q.append((i,j))
            visited.add((i,j))

def bfs():
    directions = [(1,0),(0,1),(-1,0),(0,-1)]
    dist = 1
    while q:

        for i in range(len(q)):
            k,l = q.popleft()
            for di,dr in directions:
                nk,nl = k + di, l + dr
                if 0 <= nk < r and 0 <= nl < c and (nk,nl) not in visited and grid[nk][nl] == 0:
                    grid[nk][nl] = dist
                    q.append((nk,nl))
                    visited.add((nk,nl))

        dist += 1
maxa = 0
bfs()
for i in grid:
    maxa = max(max(i), maxa)
print(maxa)

