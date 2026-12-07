class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # max_p = 0 
        # min_price = prices[0]
        # for i in prices[1:]:
        #     min_price = min(min_price,i)
        #     max_p = max(max_p,i - min_price)


        # return max_p
        curr = best = 0
        for i in range(1, len(prices)):
            diff = prices[i] - prices[i - 1]
            curr = max(0, curr + diff)
            best = max(best, curr)
        return best