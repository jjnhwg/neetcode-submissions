class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        l, r = 0, 0 
        profit = 0 
        while r < len(prices):
            
            value = prices[r] - prices[l]
            profit = max(profit, value)

            if prices[r] < prices[l]:
                l = r 
            
            r += 1 
        
        return profit


       

        