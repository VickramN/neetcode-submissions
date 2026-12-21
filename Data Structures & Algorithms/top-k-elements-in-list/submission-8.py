class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Setting up a hash table for frequency count
        groups = {}

        #setting up a list with each number going into the position of how frequent it appears
        #a number frequency will never be larger than the lenght of nums so it will always have a place
        listFreq = [[] for _ in range(len(nums) + 1)]

        #going through the list and establishing a frequency or each number; Freq Table
        for num in nums:
            groups[num] = 1 + groups.get(num, 0)

        #establishing the count of numbers in the list to access
        for num, cnt in groups.items():
            listFreq[cnt].append(num)

    
        res = []
        for i in range(len(listFreq) -1, 0, -1):
            for num in listFreq[i]:
                res.append(num)
                if len(res) == k:
                    return res


        