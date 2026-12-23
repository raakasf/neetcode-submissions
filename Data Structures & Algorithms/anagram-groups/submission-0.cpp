class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string, vector<string>> anagram;

        for(auto str : strs) {
            auto x = str;
            sort(str.begin(), str.end());
            anagram[str].push_back(x);
        }
        vector<vector<string>> ans(anagram.size());
        int i = 0;
        for(auto [key, val] : anagram) {
            ans[i++] = val;
        }

        return ans;
    }
};