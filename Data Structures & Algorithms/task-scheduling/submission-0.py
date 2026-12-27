from collections import defaultdict
import heapq as hq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        d = defaultdict(int)
        q = []
        h = []
        time = 0

        for task in tasks:
            d[task]+=1

        for key in d:
            hq.heappush(h, -d[key])

        while h or q:

            if len(q) > 0 and time - q[0][0] > n:
                t, f = q.pop(0)
                hq.heappush(h, f)

            if len(h) > 0:
                freq = hq.heappop(h)
                freq +=1

                if freq < 0:
                    q.append([time, freq])

            time+=1

        return time