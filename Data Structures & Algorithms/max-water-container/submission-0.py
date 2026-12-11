class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right, maxarea = 0, len(heights)-1, 0
        while left < right:
            breadth = right - left
            length = min(heights[right], heights[left])
            maxarea = max(maxarea, length * breadth)
            # moving greedily in hope of better height
            if heights[left] < heights[right]:
                left += 1
            else:
                right -=1
        return maxarea
