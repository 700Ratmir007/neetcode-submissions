from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()
        for i in range(k):
            while q and nums[q[-1]] <= nums[i]:
                q.pop()
            q.append(i)
        output.append(nums[q[0]])
        for r in range(k, len(nums)):
            x = nums[r]
            while q and nums[q[-1]] <= x:
                q.pop()
            q.append(r)
            if r - k == q[0]:
                q.popleft()
            output.append(nums[q[0]])
        return output

        
