class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res_index_dict = {}
        for i, n in enumerate(nums):
            res = target - n
            if res in res_index_dict:
                return [res_index_dict[res], i]
            else:
                res_index_dict[n] = i

        return []
         
