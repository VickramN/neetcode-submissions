class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        groups = {}

        listFreq = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            groups[num] = 1 + groups.get(num, 0)
        for num, cnt in groups.items():
            listFreq[cnt].append(num)

        res = []
        for i in range(len(listFreq) -1, 0, -1):
            for num in listFreq[i]:
                res.append(num)
                if len(res) == k:
                    return res


        