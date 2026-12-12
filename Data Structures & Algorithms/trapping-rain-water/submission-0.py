from collections import deque
class Solution:
    # total wate = sum of rain water on each roof
    # rain water on roof = min(min(max on left, max on right) - curr right,0)
    # max on left == keep track of the left 
    # max on the right = prepare the monotnic decreasing stack 
    def trap(self, height: List[int]) -> int:
        stack = deque()
        n = len(height)
        for i in range(n):
            while stack and height[stack[-1]] < height[i]:
                stack.pop()
            stack.append(i)
        leftmax = float('-inf')
        total = 0
        for i in range(n):
            while stack and stack[0] <=i:
                stack.popleft()
            if stack:
                rightmax = height[stack[0]]
            else:
                rightmax = 0
            water = max(min(leftmax,rightmax)-height[i],0)
            total += water
            leftmax = max(leftmax, height[i])

        return total
