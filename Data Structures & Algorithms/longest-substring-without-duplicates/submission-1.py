class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        ans = 0
        d = {}
        for r in range(len(s)):
            if s[r] not in d:
                d[s[r]] = 1
            else:
                d[s[r]] += 1
            while d[s[r]] == 2:
                if s[l] == s[r]:
                    d[s[r]] -= 1
                else:
                    del d[s[l]]
                l += 1
            ans = max(ans, r - l + 1)
        return ans