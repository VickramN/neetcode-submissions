class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        #Running through the given array
        for n in nums:
            #If the seen set has the number alreayd it is a duplicate
            if n in seen:
                return True
            elif n not in seen:
                seen.add(n)
        
        #If the code ever gets here that means no duplicates
        return False

