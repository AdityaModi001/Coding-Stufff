class Solution:
    def minimumSize(self, nums: list[int], maxOperations: int) -> int:
        def ispossible(mid,nums,maxOperations):
            total = 0 
            for num in nums:
                total += (num - 1) // mid
            return total <= maxOperations

        low = 1 
        high = max(nums)
        res = high
        while low <= high:
            mid = low + (high - low)//2
            if ispossible(mid,nums, maxOperations) == True:
                res = mid
                high = mid - 1 
            else:
                low  = mid + 1
            
        return res

    


