class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy=prices[0]
        profit=0
        for i in range(1,len(prices)):
            if prices[i]>prices[i-1]:
                profit+=prices[i]-prices[i-1]

                if prices[i]<buy:
                    buy=prices[i]
                else:
                    profit=max(profit,prices[i]-buy)
        return profit
        