class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        ans = 0
        p1 = p2 = 0
        while p2 < len(s):
            if s[p2] not in seen:
                seen.add(s[p2])
                p2 += 1
                ans = max(ans, p2 - p1)
            else:
                while s[p1] != s[p2]:
                    seen.remove(s[p1])
                    p1 += 1
                p1 += 1
                p2 += 1
        return ans
                
