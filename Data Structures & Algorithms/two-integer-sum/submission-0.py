class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res_index_dict = {}
        for i in range(len(nums)):
            res = target - nums[i]
            if res in res_index_dict:
                return [res_index_dict[res], i]
            else:
                res_index_dict[nums[i]] = i

        return []
         
