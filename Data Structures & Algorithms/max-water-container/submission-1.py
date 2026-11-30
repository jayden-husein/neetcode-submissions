class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best = 0
        i, j = 0, len(heights) - 1
        while i < j:
            print(i, j)
            area = min(heights[i], heights[j]) * (j - i)
            best = max(best, area)
            if heights[i] < heights[j]:
                i += 1
            elif heights[j] < heights[i]:
                j -= 1
            else:
                j -= 1
        return best