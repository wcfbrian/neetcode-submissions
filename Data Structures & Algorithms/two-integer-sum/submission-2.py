class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        resMap = {}
        for i, n in enumerate(nums):
            res = target - n
            if res in resMap:
                return [resMap[res], i]
            else:
                resMap[n] = i

        return []
         
