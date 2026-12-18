class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans = 0
        l = 0
        d = {}
        m = 0
        for r in range(len(s)):
            if s[r] not in d:
                d[s[r]] = 1
            else:
                d[s[r]] += 1
            m = max(m, d[s[r]])
            while r - l + 1 - m > k:
                if d[s[l]] > 1:
                    d[s[l]] -= 1
                else:
                    del d[s[l]]
                m = max(list(d.values()))
                l += 1
            ans = max(ans, r - l + 1)
        return ans