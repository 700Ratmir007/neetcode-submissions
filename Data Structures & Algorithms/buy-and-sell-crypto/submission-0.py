class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cur_min = prices[0]
        ans = 0
        for r in range(1, len(prices)):
            ans = max(ans, prices[r] - cur_min)
            cur_min = min(cur_min, prices[r])
        return ans