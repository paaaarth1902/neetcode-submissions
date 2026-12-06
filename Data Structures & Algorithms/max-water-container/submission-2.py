class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxAmount = 0
        l = 0
        r = len(heights) - 1

        while l < r:
            currAmount = min(heights[l], heights[r]) * (r - l)
            maxAmount = max(maxAmount, currAmount)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxAmount
        