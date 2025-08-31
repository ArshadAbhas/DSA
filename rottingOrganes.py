from collections import deque
ip = [[1,1,0],[0,1,1],[0,1,2]]
# i should find the minutes ==> bfs ==> should increment the minutes if the change has happened in the level wise

minutes = 0
visited = set()
row,cols = len(ip), len(ip[0])
def bfs():
    global minutes
    q = deque()
    for i in range(row):
        for j in range(cols):
            if ip[i][j] == 2:
                q.append((i,j))
                visited.add((i,j))

    directions = [(1,0),(0,1),(-1,0),(0,-1)]

    while q:
        s = len(q)
        c = False
        for o in range(s):
            p, k = q.popleft()
            for di, dr in directions:
                np, nk = p + di , k + dr
                if 0 <= np < row and 0 <= nk < cols and (np,nk) not in visited and ip[np][nk] == 1:
                    q.append((np,nk))
                    visited.add((np,nk))
                    c = True
                    ip[np][nk] = 2

        if c:
            minutes += 1
bfs()
for i in range(row):
    for j in range(cols):
        if ip[i][j] == 1:
            return -1
return minutes