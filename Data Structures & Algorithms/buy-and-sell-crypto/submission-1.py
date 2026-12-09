class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Given [int] where prices[i] is price of NeetCoin on the ith day

        May choose one day to buy, and a different day to sell
        return max profit one could achieve

        Input: prices = [10,1,5,6,7,1]
        Output: 6

        """
        profit = 0
        minBuy = math.inf
        for price in prices:
            minBuy = min(minBuy, price)
            profit = max(profit, price - minBuy)
        
        return profit
