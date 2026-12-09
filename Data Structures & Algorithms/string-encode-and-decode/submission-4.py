class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for x in strs:
            res.append(str(len(x)) + '*' + x)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            str_num = ''
            while s[i] != '*':
                str_num += s[i]
                i += 1
            num = int(str_num)
            i += 1
            cur = ''
            for _ in range(num):
                cur += s[i]
                i += 1
            res.append(cur)
        return res
