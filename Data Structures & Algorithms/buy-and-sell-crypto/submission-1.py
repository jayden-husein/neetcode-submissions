class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        i, j = 0, 1
        while j < len(prices):
            profit = prices[j] - prices[i]
            best = max(best, profit)

            if profit < 0: 
                i += 1
            else:
                j += 1

        return best
