class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currP = 0
        l, r = 0, 1

        while r < len(prices):
            if prices[l] > prices[r]:
                l = r
            else:
                profit = prices[r] - prices[l]
                currP = max(profit, currP)
            r += 1
        
        return currP