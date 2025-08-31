import heapq
class MedianFinder:

    def __init__(self):
        self.small , self.large = [],[]
        heapq.heapify(self.small)
        heapq.heapify(self.large)

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -1 * num)
        if self.small and self.large and  (-1 * self.small[0] > self.large[0]):
            heapq.heappush(self.large,-1 * heapq.heappop(self.small))
        if len(self.small) > len(self.large) + 1 :
            heapq.heappush(self.large, -1 * heapq.heappop(self.small))
        if len(self.small) + 1 < len(self.large)  :
            heapq.heappush(self.small, -1 * heapq.heappop(self.large))


    def findMedian(self) -> float:
        if len(self.small ) > len(self.large):
            return self.small[0] * -1
        elif len(self.small ) < len(self.large):
            return self.large[0]
        else:
            avg = float((self.small[0] * -1 + self.large[0]) / 2)
            return avg
# create object
medianFinder = MedianFinder()

medianFinder.addNum(1)     # arr = [1]
print(medianFinder.findMedian())  # 1.0

medianFinder.addNum(3)     # arr = [1, 3]
print(medianFinder.findMedian())  # 2.0

medianFinder.addNum(2)     # arr = [1, 2, 3]
print(medianFinder.findMedian())  # 2.0

