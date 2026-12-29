class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # time complexity is O(n), n is the number of elements in the input prices list
        # space complexity is O(1)
        maximum = 0
        l = 0

        for r in range(len(prices)):
            if prices[l] >= prices[r]:
                l = r
            else:
                profit = prices[r] - prices[l]
                maximum = max(profit, maximum)
        return maximum
        