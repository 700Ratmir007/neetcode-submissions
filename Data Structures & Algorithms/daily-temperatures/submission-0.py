class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        output = [0] * len(temperatures)
        st = []
        st.append(0)
        for i in range(1, len(temperatures)):
            if temperatures[i] <= temperatures[st[-1]]:
                st.append(i)
                continue
            while st and temperatures[st[-1]] < temperatures[i]:
                output[st[-1]] = i - st[-1]
                st.pop()
            st.append(i)
        return output