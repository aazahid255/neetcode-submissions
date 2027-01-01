# input: array of non negaitve integers, representing elevation map
# output: total amount of water trapped in between bars
# edge cases: all 0, empty hiehgt array, water not above the tallest bar

# 2 pointers?
# algo?

class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) < 3: return 0
        total = 0
        left = 0
        right = len(height) - 1
        left_max = height[left]
        right_max = height[right]
        while left < right:
            if height[left] < height[right]:
                left += 1
                left_max = max(left_max, height[left])
                total += left_max - height[left]
            else:
                right -= 1
                right_max = max(right_max, height[right])
                total += right_max - height[right]
        return total