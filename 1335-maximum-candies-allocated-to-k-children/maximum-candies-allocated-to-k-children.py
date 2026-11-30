class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        n = len(candies)
        if sum(candies) < k:
            return 0
        # each ele is a pile of candies of size candies[i]..you can divide each piles into any number of sub piles 
        
        low, high = 1 , max(candies)
        res = 0 
        while low <= high:
            mid = (low + high)//2
            child_count = sum(pile // mid for pile in candies)
            if child_count >= k:
                res = mid
                low = mid + 1
            else:
                high = mid - 1
                
        return res