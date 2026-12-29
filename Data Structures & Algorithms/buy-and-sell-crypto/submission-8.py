class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        L = 0

        for R in range(len(prices)):
            buy = prices[L]
            sell = prices[R]
            
            #whenever buying is higher than selling, we move the left pointer until selling is higher than buying
            if buy > sell:
                L = R 

            profit = sell - buy 

            #calculate the max profit here for every new left iteration
            maxprofit = max(maxprofit, profit)

        return maxprofit
        