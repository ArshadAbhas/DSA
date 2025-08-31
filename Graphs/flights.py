
n = 4
d = {i : [] for i in range(n)}
flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
src = 0
dest = 3
for flight in flights:
    i = flight[0]
    j = flight[1]
    d[i].append(j)
print(d)