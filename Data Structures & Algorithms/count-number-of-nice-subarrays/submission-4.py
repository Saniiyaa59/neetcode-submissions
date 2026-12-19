class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:

        l = 0
        m = 0
        r = 0
        curr = 0
        res = 0

        while r < len(nums):

            curr += nums[r]%2

            while curr > k:
                curr -= nums[l]%2
                l+=1
                m=l

            if curr == k:
                while nums[m]%2 == 0:
                    m+=1
                res += m - l + 1

            r+=1

        return res

