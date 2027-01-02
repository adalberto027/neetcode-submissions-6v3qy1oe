class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        seen = set()
        for p1 in range(len(nums) - 2):
            for p2 in range(p1+1, len(nums)):
                if -(nums[p1] + nums[p2]) in seen:
                    res.add(tuple(sorted([nums[p1], nums[p2], -(nums[p1] + nums[p2])])))
                seen.add(nums[p2])
            seen = set()


        return list(res)
        
        