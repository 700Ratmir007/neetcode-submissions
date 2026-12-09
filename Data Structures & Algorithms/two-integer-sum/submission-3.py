class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = set(nums)
        t = []
        d = {}
        for x in nums:
            if x in d:
                d[x] += 1
            else:
                d[x] = 1
        for x in nums:
            t.append(target - x)
        for i in range(len(t)):
            if t[i] in a and (t[i] != nums[i] or d[nums[i]] > 1):
                for j in range(len(nums)):
                    if nums[j] == t[i] and not (t[i] == nums[i] and j == i):
                        return [min(i,j), i + j - min(i,j)]
        