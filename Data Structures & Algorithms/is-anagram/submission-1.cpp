class Solution {
public:
    bool isAnagram(string s, string t) {
        std::unordered_map<char, int> counts, countt;

        for(auto x : s) {
            counts[x]++;
        }

        for(auto y : t) {
            countt[y]++;
        }
        return counts == countt;
    }
};
