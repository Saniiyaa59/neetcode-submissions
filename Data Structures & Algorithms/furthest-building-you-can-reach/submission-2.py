import heapq as hq
class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        
        q = []

        for i in range (len(heights)-1):

            if heights[i+1] <= heights[i]:
                continue

            hq.heappush(q, (heights[i+1]-heights[i], i))

            if len(q) > ladders:
                diff, idx = hq.heappop(q)
                if bricks >= diff:
                    bricks-=diff
                else:
                    return i

        return len(heights)-1