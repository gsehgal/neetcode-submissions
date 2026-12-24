class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        length = len(prices)-1
        maxPrice=prices[length]
        result=0
        for i in range(length-1,-1,-1):
            result=max(result,maxPrice-prices[i])
            maxPrice=max(maxPrice,prices[i])
        return result


        