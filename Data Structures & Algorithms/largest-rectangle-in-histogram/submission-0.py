class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)
        stack = [-1]
        maxArea = 0

        for i in range(len(heights)):
            while stack[-1] != -1 and heights[stack[-1]] >= heights[i]:
                currH = heights[stack.pop()]
                currW = i - stack[-1] - 1
                maxArea = max(maxArea, currH * currW)
            stack.append(i)
        return maxArea