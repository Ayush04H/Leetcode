class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        curr = 0
        for i in range(1,len(prices)):
            diff = prices[i] - prices[i-1]
            curr = max(curr,curr+diff)

        return curr

        