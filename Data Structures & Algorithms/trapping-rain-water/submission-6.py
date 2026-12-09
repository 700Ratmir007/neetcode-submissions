class Solution:
    def trap(self, height: List[int]) -> int:
        st = []
        st.append(0)
        ans = 0
        for i in range(1, len(height)):
            if height[i] <= height[st[-1]]:
                st.append(i)
                continue
            right = i
            while height[st[-1]] < height[right]:
                mid = st.pop()
                if not st:
                    break
                left = st[-1]
                ans += (right - left - 1) * min(height[left] - height[mid], height[right] - height[mid])
            st.append(right)
        return ans
            

        