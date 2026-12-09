class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)
        ans = 0
        cur = 0
        for x in set_nums:
            if x - 1 in set_nums:
                continue
            y = x
            cur += 1
            ans = max(ans, cur)
            while y + 1 in set_nums:
                y += 1
                cur += 1
                ans = max(ans, cur)
            cur = 0
        return ans