class Solution(object):
    def maxProfit(self, prices):
        p=0
        b = prices[0]
        for i in range(1,len(prices)):
            if prices[i]<b:
                b = prices[i]
            cp = prices[i] - b
            p = max(cp,p)
        return p
            
        