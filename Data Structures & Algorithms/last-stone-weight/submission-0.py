import heapq as hq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        q = []
        for stone in stones:
            hq.heappush(q, -stone)

        while len(q) > 1:
            x = -hq.heappop(q)
            y = -hq.heappop(q)

            hq.heappush(q, - (x-y))

        return -hq.heappop(q)
        
