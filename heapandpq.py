a = [1, 5, 7, 6, 9, 4, 2, 3, 5, -1]

def minheap(a, i, n):
    smallest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and a[left] < a[smallest]:
        smallest = left
    if right < n and a[right] < a[smallest]:
        smallest = right

    if smallest != i:
        a[smallest], a[i] = a[i], a[smallest]
        minheap(a, smallest, n)

def build_heap(a):
    n = len(a)

    for i in range(n//2 - 1, -1, -1):
        minheap(a, i, n)
def build_maxheap(a):
    n = len(a)

    for i in range(n // 2 - 1, -1, -1 ):
        maxheap(a, i, n)
def maxheap(a,i,n):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if  left < n and a[left] > a[largest]:
        largest = left
    if  right < n and a[right] > a[largest]:
        largest = right
    if largest != i:
        a[largest], a[i] = a[i], a[largest]
        maxheap(a, largest, n)
# print("Before:", a)
# build_heap(a)
# print("After: ", a)
build_maxheap(a)
print(a)
def insertk(a, val):
    a.append(val)
    i = len(a) - 1

    while i > 0:
        parent = (i - 1) // 2
        if a[i] < a[parent]:   # for min-heap
            a[i], a[parent] = a[parent], a[i]
            i = parent
        else:
            break


def heappop(a):
    if len(a) == 0:
        return None

    root = a[0]  # the min element to return
    a[0] = a[-1]  # move last element to root
    a.pop()  # remove last element

    # bubble down (heapify from root)
    i, n = 0, len(a)
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        smallest = i

        if left < n and a[left] < a[smallest]:
            smallest = left
        if right < n and a[right] < a[smallest]:
            smallest = right

        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
            i = smallest
        else:
            break

    return root
def heapop1(a):
    root = a[0]
    a[0], a[-1] = a[-1], a[0]
    a.pop()
    i, n = 0, len(a)
    while True:
        largest = i
        left, right= 2 * i + 1, 2 * i + 2
        if left < n and a[left] > a[largest]:
            largest = left
        if right < n and a[right] > a[largest]:
            largest = right
        if largest != i:
            a[i], a[largest] = a[largest],a[i]
            i = largest
        else:
            break
    return root

def heapsort(a):
    n = len(a)
    l = []
    while (n > 0):
        l.append(heapop1(a))
        n -= 1
    return l
# insertk(a, -2)
print (a)
# print(heappop(a))
print(heapsort(a))
