import sys
class Solution:
    def numOfSubarrays(self, nums: list[int], k: int, threshold: int) -> int:
        n = len(nums)
        for i in range(1,n):
            nums[i] += nums[i-1]
        print(nums)
        i =  0
        j = k - 1
        value = 0 
        count = 0 
        while j < n:
            if (j - i) + 1 == k:
                if (nums[j] - value)//k >= threshold:
                    count += 1
            value = nums[i]
            j += 1
            i +=1
            
        return count
                

                