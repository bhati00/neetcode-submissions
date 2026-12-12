class Solution:
    # water on top of individual roof = min(of both left hights) - curr height
    # move pointer in direction of min height, since this shit is bottleneck
    # if no max left on the min side, no need to calculate the water there 
    def trap(self, height: List[int]) -> int:
        leftmax, rightmax = 0, 0
        left, right = 0, len(height) - 1
        total = 0
        while left <= right:
            if height[left] <= height[right]:
                if height[left] >= leftmax:
                    leftmax = height[left]
                else:
                    total += leftmax - height[left]
                left += 1
            else:
                if height[right] >= rightmax:
                    rightmax = height[right]
                else:
                    total += rightmax - height[right]
                right -= 1
        return total

        