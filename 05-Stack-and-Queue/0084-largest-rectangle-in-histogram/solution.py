class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Append a sentinel height 0 to flush remaining bars
        heights.append(0)
        stack = [-1]  # stack holds indices, -1 is sentinel for width calculation
        max_area = 0
        for i, h in enumerate(heights):
            # While current height is less than height at stack top, compute area
            while stack[-1] != -1 and h < heights[stack[-1]]:
                height = heights[stack.pop()]
                width = i - stack[-1] - 1  # distance between current index and new top
                max_area = max(max_area, height * width)
            stack.append(i)
        return max_area
