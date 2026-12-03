class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        max_area = 0
        while left < right:
            # width between the two lines
            width = right - left
            # height is limited by the shorter line
            if height[left] < height[right]:
                cur_area = width * height[left]
                max_area = max(max_area, cur_area)
                left += 1  # move shorter line inward
            else:
                cur_area = width * height[right]
                max_area = max(max_area, cur_area)
                right -= 1  # move shorter line inward
        return max_area
