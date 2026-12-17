class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        d = set(nums)
        res = 0

        for i in range (len(nums)):

            count = 0
            num = nums[i]
            while num-1 in d:
                num-=1

            while num in d:
                d.remove(num)
                num += 1
                count += 1

            res = max(res, count)


        return res