class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        
        res_m = []
        for key, val in freq.items():
            res_m.append([val,key])
        res_m.sort()

        res = []
        index = 1
        while index <= k:
            res.append(res_m.pop()[1])
            index += 1
        return res

        