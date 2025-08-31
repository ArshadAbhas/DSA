a = [-2,3,-4]
m = 0
currmax, currmin = 1, 1
for i in range(len(a)):

    temp = a[i] * currmax
    currmax = max(a[i], a[i] * currmax, a[i] * currmin)
    currmin = min(a[i], temp, a[i] * currmin)
    m = max(m, currmax)
print(m)

