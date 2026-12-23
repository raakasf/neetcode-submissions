class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> mp;

        for(int num : nums) {
            mp[num]++;
        }

        priority_queue<pair<int, int>> pq;
        vector<int> res;
        for(auto kv : mp) {
            pq.push({kv.second, kv.first});
            if(pq.size() > (int)mp.size() - k) {
                res.push_back(pq.top().second);
                pq.pop();
            }
        }
        return res;
    }
};