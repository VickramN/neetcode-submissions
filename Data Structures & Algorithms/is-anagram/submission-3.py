class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tSorted = "".join(sorted(t))
        sSorted = "".join(sorted(s))
        return True if tSorted == sSorted else False