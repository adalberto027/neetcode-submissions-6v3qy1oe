from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        keys = defaultdict(list)
        for e in strs:
            temp = [0] * 122
            for el in e:
               temp[ord(el) - ord('a')] += 1

            keys[tuple(temp)].append(e)
        
        return list(keys.values())
         

        