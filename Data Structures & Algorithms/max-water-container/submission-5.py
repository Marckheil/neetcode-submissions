class Solution:
    def maxArea(self, heights: List[int]) -> int:
    
    ## area of a container = min(l ,r) * r-l

        l, r = 0, len(heights) - 1
        best = 0

        while l < r:
            area = (r-l) * min(heights[l], heights[r])
            best = max(area, best)

            if heights[l] > heights[r]:
                r -= 1
            else: l += 1

        return best
            

    

        