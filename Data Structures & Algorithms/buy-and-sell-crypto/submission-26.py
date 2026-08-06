class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # max_profit = 0
        # for i in range(len(prices)):
        #    for j in range(i+1,len(prices)):
        #        profit = prices[j] - prices[i]
        #       if profit > max_profit:
        #           max_profit = profit

        # return max_profit
        min_price = 1000000000
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price

            profit = price - min_price

            if profit > max_profit:
                max_profit = profit
        return max_profit
