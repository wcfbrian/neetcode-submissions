class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> resMap;

        for(int i=0; i < nums.size(); i++){
            int n = nums[i];
            int res = target - n;

            if(resMap.find(res) != resMap.end()){
                return {resMap[res], i};
            } else {
                resMap[n] = i;
            }

        }

        return {};

    }
};
