# input: list of possible coins, target amount, both integers
# output: minimum number of coins needed for target
# edge cases: no coins, amount 0 = 0

# 1-d dp
# loop through every number up to amount
# loop through coins 
# if c < a:
# dp[a] = min(dp[a], 1 + dp[a - c])
# dp = [] * n
# dp[0] = 0

# intialize dp array
# loop through every number up to amount
# loop through all my coin values and update my dp array with my recurrsne relation
# return dp[a] if it is a value, if it is 0, return -1
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            for c in coins:
                if c <= a:
                    dp[a] = min(dp[a], 1 + dp[a-c])
        if dp[amount] > amount:
            return -1
        else:
            return dp[amount]
        