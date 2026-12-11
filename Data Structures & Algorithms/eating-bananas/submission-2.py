class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # array of eating speeds, binary search, start at mid
        # for each, compute time to eat 
        lo, hi = 0, max(piles)
        

        while lo < hi:
            mid = (lo + hi) // 2
            hours =  sum(math.ceil(p/mid) for p in piles)
            if hours <= h:
                hi = mid
            else:
                lo = mid + 1
        return hi
                
        