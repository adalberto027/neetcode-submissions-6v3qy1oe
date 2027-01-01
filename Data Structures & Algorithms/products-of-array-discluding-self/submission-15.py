class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        postfix = [1]

        for i, e in enumerate(nums):
            prefix.append(prefix[-1] * e)
        for i, e in enumerate(reversed(nums)):
            postfix.append(postfix[-1] * e)
        
        ans = []

        for i in range(1, len(prefix)):
            ans.append(prefix[i-1] * postfix[-i-1])
        return ans
    
        