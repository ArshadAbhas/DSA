#prime algo
import heapq
points = [[0,0],[2,2],[3,3],[2,4],[4,2]]
d = {}##adj list
n = len(points)
d = {i : [] for i in range(n)}
for i in range(n):
    x1, y1 = points[i]
    for j in range(i + 1, n):
        x2,y2 = points[j]
        dist = abs(x1 - x2) + abs(y1 - y2)
        d[i].append([dist, j])
        d[j].append([dist, i])
res = 0
minh = [[0,0]]
heapq.heapify(minh)
visit = set()
v = []
print(d)
while len(visit) != len(points):
    c, n = heapq.heappop(minh)
    if n not in visit:
        res += c
        visit.add(n)
        v.append(n)
        for neicost, nei in d[n]:
            if nei not in visit:
                heapq.heappush(minh,[neicost, nei])
print(res)
