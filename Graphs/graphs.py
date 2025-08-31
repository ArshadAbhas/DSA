edge_list = [[0,1],[0,2],[2,3],[3,4],[1,4],[1,0]]
from collections import  defaultdict,deque
adjacnecy_list = {}
adj_mat = []
for i in range(4):
    adj_mat.append([0] * 5 )
for i,j in edge_list:
    adj_mat[i][j] = 1

#     print(i," ", j)
d = defaultdict(list)
for i, j in edge_list:
    d[i].append(j)
print(d)

seen = set()

def dfs(a):
    print(a)
    seen.add(a)
    for i in d[a]:
        if i not in seen:

            dfs(i)
stack = [0]
seen1 = set()

def dfs1(a = 0):
    while stack:

        a = stack.pop()
        seen1.add(a)
        print(a)
        for i in d[a]:
            if i not in seen1:

                stack.append(i)
q = deque([0])
seen2 = set()
def bfs(a = 0):
    while q:
        a = q.popleft()
        seen2.add(a)
        print(a)
        for i in d[a]:
            if i not in seen2:
                q.append(i)


dfs(1)
print("STACK")
dfs1()
print ("BFS")
bfs()