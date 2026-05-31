class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        list_num = {}
        for i,n in enumerate(nums):
            diff = target - n
            if diff in list_num:
                return [list_num[diff],i]
            list_num[n] = i
