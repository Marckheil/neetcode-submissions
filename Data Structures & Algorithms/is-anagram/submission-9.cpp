class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.size() != t.size()) {
            return false;
        }
        std::set<char> sSet(s.begin(), s.end());
        std::set<char> tSet(t.begin(), t.end());
        return (sSet == tSet);
        
    }
};
