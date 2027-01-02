class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        ans_map = {}

        for n in nums:
            if n - 1 not in nums:
                temp = set()
                while n in nums:
                    temp.add(n)
                    n += 1
                ans_map[n] = temp
        print(ans_map)

        max_ = 0
        for n in ans_map.values():
            max_ = max(max_, len(n))
        return max_
            