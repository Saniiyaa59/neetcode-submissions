import heapq as hq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        q = []

        for i in range (len(nums)):

            if len(q) < k:
                hq.heappush(q, nums[i])

            elif nums[i] > q[0]:
                hq.heappop(q)
                hq.heappush(q, nums[i])
            # print(q)
        return hq.heappop(q)
