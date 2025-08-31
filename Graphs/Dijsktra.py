from collections import defaultdict
import  heapq
p = [[0,1,3],[1,2,6],[2,3,9],[0,3,3],[3,1,4]]

def dijkstra(ip=p, vertex=5):
    d = defaultdict(list)
    for edge in ip:
        u, v, w = edge  # unpack properly
        d[u].append((v, w))  # edge u -> v with weight w
        d[v].append((u, w))  # if graph is undirected
    dist = [1000] * vertex
    stack = []
    heapq.heapify(stack)
    source = 0
    dist[source] = 0
    heapq.heappush(stack, [dist[source], source])
    while len(stack) != 0:
        nodedistance, node= heapq.heappop(stack)
        if nodedistance > dist[node]: continue
        for  n, w in d[node]:

            if (nodedistance + w < dist[n]):

                dist[n] = nodedistance + w
                heapq.heappush(stack, [dist[n], n])
    print(dist)
dijkstra()


