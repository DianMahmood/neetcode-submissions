class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        amount = 0
        height = 0
        l, r = 0, len(heights) - 1

        while l < r:
            if height == heights[l]:
                l += 1
            elif height == heights[r]:
                r -= 1

            height = min(heights[l], heights[r])
            amount = max(amount, (r - l) * height)
        
        return amount