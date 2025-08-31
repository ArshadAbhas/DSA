from collections import defaultdict
pre = [[0,1],[1,0]]
def canFinish( numCourses, pre) :
    d = {i : [] for i in range(numCourses)}
    for a, b in pre:
        d[a].append(b)
    visited = set()
    def dfs(a):
        if a in visited : return False
        if d[a] == []: return True

        visited.add(a)
        for i in d[a]:
            if not dfs(i) : return False
        visited.remove(a)
        d[a] = []
        return True
    for i in range(numCourses):
        if not dfs(i): return False
    return True
print(canFinish(2,pre))

