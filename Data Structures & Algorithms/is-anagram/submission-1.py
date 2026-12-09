class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s = {}
        dict_t = {}
        seen_s = set()
        seen_t = set()
        for x in s:
            if x in seen_s:
                dict_s[x] += 1
            else:
                dict_s[x] = 1
                seen_s.add(x)
        for x in t:
            if x in seen_t:
                dict_t[x] += 1
            else:
                dict_t[x] = 1
                seen_t.add(x)
        if dict_s == dict_t:
            return True
        return False