class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        L = height[l]
        R = height[r]
        ans = 0
        while l <= r:
            if L <= R:
                ans += L - height[l]
                l += 1
                if l < len(height):
                    L = max(L, height[l])
            else:
                ans += R - height[r]
                r -= 1
                if r > -1:
                    R = max(R, height[r])
        return ans

        