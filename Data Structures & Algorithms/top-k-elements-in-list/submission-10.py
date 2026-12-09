class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_nums = {}
        for x in nums:
            dict_nums[x] = dict_nums.get(x, 0) + 1
        a = [[] for _ in range(len(nums) + 1)]
        for key, val in dict_nums.items():
            a[val].append(key)
        cnt = k
        res = []
        for i in range(-1, -len(nums) - 2, -1):
            if len(a[i]) > 0:
                for j in range(len(a[i])):
                    if cnt > 0:
                        res.append(a[i][j])
                        cnt -= 1
                    if cnt == 0:
                        return res

            
