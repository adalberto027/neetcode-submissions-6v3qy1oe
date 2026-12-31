from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def mapping(s: str) -> List[int]:
            temp = [0] * 122
            for e in s:
               temp[ord(e) - ord('a')] += 1
            return tuple(temp)
        
        keys = defaultdict(list)
        for e in strs:
            keys[mapping(e)].append(e)
        
        return list(keys.values())
         

        