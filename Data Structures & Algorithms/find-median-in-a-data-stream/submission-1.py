import heapq as hq
class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []
        
    def addNum(self, num: int) -> None:

        if not self.left or -num > self.left[0]:
            hq.heappush(self.left, -num)
        else:
            hq.heappush(self.right, num)

        if len(self.right) > len(self.left):
            hq.heappush(self.left, -hq.heappop(self.right))

        if len(self.left) - len(self.right) > 1:
            hq.heappush(self.right, -hq.heappop(self.left))


    def findMedian(self) -> float:
        # print(self.left, self.right)

        if len(self.left) > len(self.right):
            return -self.left[0]

        return (-self.left[0] + self.right[0]) / 2
        
        