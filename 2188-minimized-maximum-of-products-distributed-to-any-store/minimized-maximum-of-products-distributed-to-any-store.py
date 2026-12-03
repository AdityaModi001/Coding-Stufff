import math
class Solution:
    def minimizedMaximum(self, n: int, quantities: list[int]) -> int:
        max_ = float('inf')
        n_ = len(quantities)
        low = 1
        high = max(quantities)  
        while low < high:
            count1 = 0
            mid = (low + high)//2
            for i in range(n_):
                count1 += math.ceil(quantities[i]/mid)
            if count1 <= n:
                high = mid
            elif count1 > n:
                low = mid + 1
        
        return low


       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # max_ = float('inf')
        # n = len(quantities)
        # min_g = 0 
        # max_g = max(quantities)
        # while min_g < max_g:
        #     mid = (min_g + max_g)//2
        #     for i in range(n):
        #         res = []
        #         count1 = quantities[i] // mid
        #         rem = quantities[i] % mid
        #         res.extend([mid] * count1)
        #         if rem > 0:
        #             res.append(rem)
        #     if len(res) == n:
        #         if max(res) < max_:
        #             max_ = max(res)
            
        #     max_g = mid
        
        # return max_