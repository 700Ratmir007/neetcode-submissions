class Solution:
    def isPalindrome(self, s: str) -> bool:
        t = []
        for x in s:
            if x >= 'a' and x <= 'z':
                t.append(x)
            elif x >= 'A' and x <= 'Z':
                t.append(x)
            elif x >= '0' and x <= '9':
                t.append(x)
        w = ''.join(t).lower()
        for i in range(len(w) // 2):
            if w[i] != w[-1 - i]:
                return False
        return True
