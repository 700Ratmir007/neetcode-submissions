class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dict_s1 = {}
        for x in s1:
            dict_s1[x] = 1 + dict_s1.get(x, 0)
        if len(s2) < len(s1):
            return False
        d = {}
        for i in range(len(s1)):
            d[s2[i]] = 1 + d.get(s2[i], 0)
        if d == dict_s1:
            return True
        for r in range(len(s1), len(s2)):
            if d[s2[r - len(s1)]] == 1:
                del d[s2[r - len(s1)]]
            else:
                d[s2[r - len(s1)]] -= 1
            d[s2[r]] = 1 + d.get(s2[r], 0)
            if d == dict_s1:
                return True
        return False