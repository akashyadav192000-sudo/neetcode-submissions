class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        rep = {}
        for i in nums:
            if i in rep:
                rep[i] += 1
            else:
                rep[i] = 1

        for i in rep.values():
            if i > 1:
                return True
        return False
                