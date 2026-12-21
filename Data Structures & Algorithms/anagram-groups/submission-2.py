class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        
        groups = {}

        for string in strs:

            alphaTrack = [0] * 26

            for char in string:

                index = ord(char) - ord('a')

                alphaTrack[index] += 1

            key = tuple(alphaTrack)

            if key not in groups:
                groups[key] = []
            groups[key].append(string)
        return list(groups.values())



        