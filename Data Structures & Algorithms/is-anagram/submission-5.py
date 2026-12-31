from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            wrd1 = defaultdict(int)
            wrd2 = defaultdict(int)

            for i in range(len(s)):
                wrd1[s[i]] += 1
                wrd2[t[i]] += 1
        return wrd1 == wrd2
        