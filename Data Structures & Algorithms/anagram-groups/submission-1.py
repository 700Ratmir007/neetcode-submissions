class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            dict_s = {}
            for x in s:
                if x in dict_s:
                    dict_s[x] += 1
                else:
                    dict_s[x] = 1
            if frozenset(dict_s.items()) in d:
                d[frozenset(dict_s.items())].append(s)
            else:
                d[frozenset(dict_s.items())] = [s]
        res = []
        for x in d.values():
            res.append(x)
        return res