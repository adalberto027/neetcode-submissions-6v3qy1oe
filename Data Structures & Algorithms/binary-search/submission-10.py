class Solution:
    def search(self, nums: List[int], target: int) -> int:

        p1 = 0
        p2 = len(nums) - 1

        while p1 <= p2:
            m = (p1 + p2) // 2
            if nums[m] > target:
                p2 = m - 1
            elif nums[m] < target:
                p1 = m + 1
            else:
                return m
        return -1
        