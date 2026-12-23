class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> hash;
        int n = nums.size();

        for(auto i = 0; i < nums.size(); i++) {
            hash[nums[i]] = i;
        }

        for(auto i = 0; i < nums.size(); i++) {
            int complement = target - nums[i];
            if(hash.count(complement) && hash[complement] != i) {
                return {i, hash[complement]};
            }
        }
        return {};
    }
};