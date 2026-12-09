class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_nums = {}
        for x in nums:
            if x in dict_nums:
                dict_nums[x] += 1
            else:
                dict_nums[x] = 1
        t = []
        for key, val in dict_nums.items():
            t.append((val, key))
        t.sort()
        res = []
        for i in range(k):
            res.append(t[-1 - i][1])
        return res