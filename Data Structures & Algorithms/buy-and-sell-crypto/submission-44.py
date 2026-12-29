class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum = 0
        l = 0

        for r in range(len(prices)):
            if prices[l] >= prices[r]:
                l = r
            else:
                profit = prices[r] - prices[l]
                maximum = max(profit, maximum)
        return maximum
        