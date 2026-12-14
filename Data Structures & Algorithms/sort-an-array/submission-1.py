class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def merge(arr1, arr2):
            i = 0
            j = 0
            res = []
            while (i < len(arr1) and j < len(arr2)):
                if arr1[i] <= arr2[j]:
                    res.append(arr1[i])
                    i+=1
                
                else:
                    res.append(arr2[j])
                    j+=1

            if i < len(arr1):
                res = res + arr1[i:]

            elif j < len(arr2):
                res = res + arr2[j:]

            print(arr1, arr2, res)
            return res

        
        def divide(l ,r):

            if (l >= r):
                return [nums[l]]

            mid = (l+r)//2
            left = divide(l, mid)
            right = divide(mid+1, r)

            return merge(left, right)

        return divide(0, len(nums)-1)

