class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minBuy = math.inf
        profit = 0
        for price in prices:
            profit = max(profit, price - minBuy) 
            minBuy = min(minBuy, price)
        return profit