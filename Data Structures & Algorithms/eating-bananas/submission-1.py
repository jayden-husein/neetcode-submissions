import math  
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # binary search for k: lower is 1 
        # upper is based on the max pile -> if u can eat max pile in 1 hr, u can also eat everything else
        # in 1 hr 
        lower = 1
        upper = max(piles)
        while lower <= upper: 
            k = lower + ((upper - lower) // 2)
            total_hours = 0
            for n in piles: 
                total_hours += math.ceil(n / k)
            if total_hours <= h:
                upper = k - 1
            else: 
                lower = k + 1
        return upper + 1