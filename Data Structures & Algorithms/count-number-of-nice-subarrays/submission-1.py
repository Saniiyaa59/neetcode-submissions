from collections import defaultdict
class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:

        d = defaultdict(int)
        countOdds = 0
        res = 0

        for num in nums:

            countOdds += num % 2
            if countOdds == k:
                res += 1
            diff = countOdds - k
            res += d[diff]
            d[countOdds] += 1

        return res




