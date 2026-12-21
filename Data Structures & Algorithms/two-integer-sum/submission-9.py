from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        differences = defaultdict(list)

        for i in range(len(nums)):

            diff = target - nums[i]
            if diff in differences:
                return[differences[diff], i]
            else:
                differences[nums[i]] = i
