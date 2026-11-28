# input: integer array prices
# output: max profit, if any can be made, return 0 if no tansactions
# edge cases: strictly decreasing arrya, only one day in array, only 2 numbers in array, empty array, negative nuymbers?

# sliding window

# buy and sell pointer (left and right)
# start buy on the first num, sell on the second
# save buy as the first num. if sell is positive, save it as max profit, and move right one forward
# if right is either cheapter than the left, or its negative, jsut move the buy pointer right by 1 and the sell pionter right by 1

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buy = 0
        sell = 1
        if len(prices) == 1: return max_profit
        while sell < len(prices):
            if prices[sell] - prices[buy] > 0:
                max_profit = max(max_profit, prices[sell] - prices[buy])
                sell += 1
            else:
                buy = sell
                sell += 1
        return max_profit
        