class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        for x in s:
            if st and ((st[-1] == '(' and x == ')') or (st[-1] == '[' and x == ']') or (st[-1] == '{' and x == '}')):
                st.pop()
            else:
                st.append(x)
        if not st:
            return True
        return False