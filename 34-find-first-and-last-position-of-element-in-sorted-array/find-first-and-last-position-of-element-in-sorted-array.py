import sys
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        if n == 0:
            return [-1,-1]
        def left_search(low,high):
            ans = None
            while low <= high:
                mid1 = (low + high)//2
                if nums[mid1] == target:
                    ans = mid1 
                    high = mid1 - 1
                elif nums[mid1] < target:
                    low = mid1 + 1
                else:
                    high = mid1 - 1
            return ans


        def right_search(low,high):
            ans = None
            while low <= high:
                mid2 = (low + high)//2
                if nums[mid2] == target:
                    ans = mid2
                    low = mid2 + 1
                elif nums[mid2] < target:
                    low = mid2 + 1
                else:
                    high = mid2 - 1   
            return ans

        low = 0 
        high = n - 1
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] == target:
                mid1 = left_search(low, mid - 1)
                mid2 = right_search(mid + 1, high)
                
                start = mid1 if mid1 is not None else mid
                end = mid2 if mid2 is not None else mid
                return [start, end]
            elif nums[mid] < target:
                low = mid + 1             
            else:                         
                high = mid - 1            
        return [-1, -1]