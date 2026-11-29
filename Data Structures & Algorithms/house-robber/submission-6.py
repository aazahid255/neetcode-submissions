# input: integer array nums, each index reps money oin the house
# output: max money that we can rob without robbing adhacnet house
# edge caeses: nums is empty, nums is only one house, nums is 2 houses

# 1-d dp, recurrence relation?
# dp[i] = max(dp[i-1], nums[i] + dp[i-2])
# return dp[n]
# dp[0] = nums[0]


class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return max(nums)
        dp = [0] * n
        dp[1] = max(nums[0], nums[1])
        dp[0] = nums[0]
        for i in range(2, n):
            dp[i] = max(dp[i-1], nums[i] + dp[i-2])
        return dp[n-1]

        