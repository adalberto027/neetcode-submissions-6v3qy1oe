from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], kht: int) -> List[int]:
        counter = defaultdict(int)
        for e in nums:
            counter[str(e)] += 1
        
        sort = [0] * (max(counter.values()) + 1)

        for k, v in counter.items():
            if sort[v] == 0:
                sort[v] = [int(k)]
            else:
                sort[v] += [int(k)]

        print(sort)
        ans = []
        for i in range(len(sort)-1,-1,-1):
            if sort[i] != 0 and kht > 0:
                ans += sort[i]
                kht -= len(sort[i])
        return ans

        