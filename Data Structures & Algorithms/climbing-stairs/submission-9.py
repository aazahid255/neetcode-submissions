# input: n representing number of steps for staircase
# outpuyt: # of distinct ways to reach top
# edgecases: n = 0, n = 1, n = 2

# dynamic programming 1-d 

# at each step, i can reach it by either taking 1 step from all the ways in the previous way, or 1 step in the all the ways from 2 steps ago

# dp[i] = dp[i-1] + dp[i + 1]
# dp[0] = 0
# dp[1] = 1
# dp[2]= 2
class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n + 1)
        if n == 1: return 1
        if n == 2: return 2
        dp[0] = 0
        dp[1] = 1
        dp[2] = 2
        for i in range(3, n + 1):
            dp[i] = dp[i - 2] + dp[i - 1]
        return dp[n]        