class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)

        ple = [-1] * n  # index of previous strictly smaller element, or -1
        nle = [n] * n   # index of next smaller-or-equal element, or n
        stack = []

        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                nle[stack.pop()] = i
            if stack:
                ple[i] = stack[-1]
            stack.append(i)
        maxarea = float('-inf')
        for i in range(n):
            length = max(nle[i]-ple[i]-1,1)
            maxarea = max(maxarea, length*heights[i])
        return maxarea

