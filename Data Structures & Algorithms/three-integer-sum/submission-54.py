class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums.sort()
        for p1 in range(len(nums) - 2):
            p2 = p1+1
            while len(nums) > p2+3 and nums[p2 + 2] == nums[p1]:
                p2 += 1 
            p3 = len(nums) - 1

            while p2 < p3:
                if nums[p1] + nums[p2] + nums[p3] > 0:
                    p3 -= 1
                elif nums[p1] + nums[p2] + nums[p3] < 0:
                    p2 += 1
                else:
                    ans.add((nums[p1], nums[p2], nums[p3]))
                    p2 += 1
                    p3 -= 1
        return list(ans)
        