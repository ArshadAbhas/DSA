#multisource bfs
from collections import deque
ip =  [
  [2147483647,-1,0,2147483647],
  [2147483647,2147483647,2147483647,-1],
  [2147483647,-1,2147483647,-1],
  [0,-1,2147483647,2147483647]
]
visited  = set()
dist = 0
q = deque()
r, c = len(ip), len(ip[0])
for i in range(r):
  for j in range(c):
    if ip[i][j] == 0:
      q.append((i, j))
      visited.add((i,j))

def bfs():
  directions = [(0,1),(1,0),(-1,0),(0,-1)]
  dist = 1

  while q:


      for _ in range(len(q)):
        a = q.popleft()
        k, l = a
        for di,dr in directions:
          nk, nl = k + di , l + dr
          if 0 <= nk < r and 0 <= nl < c and (nk, nl) not in visited and ip[nk][nl] != -1:
            q.append((nk, nl))
            ip[nk][nl] = dist
            visited.add((nk,nl))
      dist += 1
  return dist
a = bfs()
print(ip)