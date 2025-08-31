

timer = 1

connections = [[0,1],[1,2],[2,0],[1,3]]
n = 4
d = {i: [] for i in range(n)}
for i,j in connections:
    d[i].append(j)
    d[j].append(i)
def dfs (node, parent, tin, low, res, visited):
    global timer
    print("low == >", low)
    print("tin == >", tin)
    low[node] = tin[node] = timer
    visited.add(node)
    timer = timer + 1
    for i in d[node]:
        if i == parent:
            continue
        if i not in visited :
            visited.add(i)
            dfs(i, node, tin, low, res, visited)
            low[node] = min(low[node], low[i])
            ## if bridge exist
            if low[i] > tin[node]:
                res.append([node, i])
        else:
            low[node] = min(low[node], tin[i])


connections = [[0,1],[1,2],[2,0],[1,3]]
n = 4
d = {i: [] for i in range(n)}
for i,j in connections:
    d[i].append(j)
    d[j].append(i)
tin = [float('inf')] * n # time of insertions
low = [float('inf')] * n #lowest time of insertions
res = [] # it contains bridges
visited = set()
dfs (0, -1, tin, low, res, visited)
print(res)
