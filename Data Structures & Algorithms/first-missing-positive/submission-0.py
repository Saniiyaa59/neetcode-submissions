class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        
        for i in range (len(nums)):

            while (nums[i] != i+1):
                if (nums[i] <= 0 or nums[i] > len(nums)):
                    break

                #where should nums[i] be? => idx = nums[i]-1
                idx = nums[i]-1
                if (nums[idx] == idx+1):
                    break
                nums[i], nums[idx] = nums[idx], nums[i]
            
        for i in range (len(nums)):
            if nums[i] != i+1:
                return i+1
        
        return len(nums)+1
            