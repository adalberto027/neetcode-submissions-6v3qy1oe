class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        prev_elements = {}

        for i, e in enumerate(nums):
            if (target - e) in prev_elements:
                return [prev_elements[(target - e)], i]
            prev_elements[e] = i
        