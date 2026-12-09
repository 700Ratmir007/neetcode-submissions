class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for x in tokens:
            if x == '+':
                a = st.pop()
                b = st.pop()
                st.append(a + b)
            elif x == '-':
                a = st.pop()
                b = st.pop()
                st.append(b - a)
            elif x == '*':
                a = st.pop()
                b = st.pop()
                st.append(a * b)
            elif x == '/':
                a = st.pop()
                b = st.pop()
                st.append(int(b / a))
            else:
                st.append(int(x))
        return st.pop()