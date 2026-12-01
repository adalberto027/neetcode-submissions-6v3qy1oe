class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        p1 = 0
        for p2, e in enumerate(prices):
            ans = max(ans, (prices[p2] - prices[p1]))
            if prices[p2] < prices[p1]:
                p1 = p2
        return ans

        