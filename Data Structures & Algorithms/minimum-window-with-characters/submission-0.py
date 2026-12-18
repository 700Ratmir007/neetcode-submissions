class Solution:
    def minWindow(self, s: str, t: str) -> str:
        dict_t = {}
        for x in t:
            dict_t[x] = 1 + dict_t.get(x, 0)
        l = 0
        d = {}
        bad = len(dict_t)
        ans = float("inf")
        res = ""
        for r in range(len(s)):
            if s[r] in dict_t:
                if s[r] not in d and dict_t[s[r]] == 1:
                    bad -= 1
                elif s[r] in d and dict_t[s[r]] - d[s[r]] == 1:
                    bad -= 1
            d[s[r]] = 1 + d.get(s[r], 0)
            while bad == 0:
                if ans > r - l + 1:
                    ans = r - l + 1
                    res = (l, r)
                if s[l] in dict_t:
                    if d[s[l]] == dict_t[s[l]]:
                        bad += 1
                if d[s[l]] == 1:
                    del d[s[l]]
                else:
                    d[s[l]] -= 1
                l += 1
        if res == "":
            return res
        return s[res[0]:res[1] + 1]
                        