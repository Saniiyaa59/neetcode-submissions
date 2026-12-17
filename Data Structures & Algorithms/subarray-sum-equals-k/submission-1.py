from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        d = defaultdict(int)
        d[0] = 1
        currSum = 0
        res = 0

        for num in nums:
            currSum += num
            diff = currSum - k
            if diff in d:
                res += d[diff]
            d[currSum] += 1

        return res

