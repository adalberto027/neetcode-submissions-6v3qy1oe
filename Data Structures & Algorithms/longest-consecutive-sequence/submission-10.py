class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        ans = 0
        for n in nums:
            if n - 1 not in nums:
                temp = set()
                while n in nums:
                    temp.add(n)
                    n += 1
                ans = max(ans, len(temp))
        return ans
            