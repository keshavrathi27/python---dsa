class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        i,ans=0,0
        j=1

        while j<len(prices):
            if prices[i] < prices[j]:
                ans = max(ans,prices[j]-prices[i])
            else:
                i = j
            j+=1

        return ans