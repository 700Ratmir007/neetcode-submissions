class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = max(piles)
        l = 1
        r = max(piles)
        while l < r:
            mid = (r + l) // 2
            cnt_mid = 0
            for i in range(len(piles)):
                cnt_mid += (piles[i] + mid - 1) // mid
            if cnt_mid <= h:
                r = mid
            else:
                l = mid + 1
        return l