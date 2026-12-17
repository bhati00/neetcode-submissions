class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        currmin = float("inf")
        for i in range(len(prices)):
            if currmin > prices[i]:
                currmin = prices[i]
            else:
                profit = max(profit, prices[i]-currmin)
        return profit
