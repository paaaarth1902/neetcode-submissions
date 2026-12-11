class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxPft = 0
        currBest = prices[0]

        for price in prices:
            currBest = min(price, currBest)
            profit = price - currBest
            maxPft = max(maxPft, profit)
        
        return maxPft



