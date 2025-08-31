s = "abba"
r = []
l = []
def part(i = 0):
    if i == len(s):
        r.append(l[:])
        return
    for j in range(i, len(s)):
        l.append(s[i : j + 1])
        part(j + 1)
        l.pop()
part()
print(r)

