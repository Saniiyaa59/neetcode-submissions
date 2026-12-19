from collections import defaultdict
class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:

        d = defaultdict(int)
        countOdds = 0
        res = 0

        for num in nums:

            if num % 2 != 0:
                countOdds += 1

            if countOdds == k:
                res += 1

            diff = countOdds - k
            if diff in d:
                res += d[diff]
            d[countOdds] += 1

        return res




