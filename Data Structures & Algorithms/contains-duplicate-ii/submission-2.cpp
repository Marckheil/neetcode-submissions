class Solution {
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) {
        unordered_map<int, int> seen;
        
        for (int r = 0; r < nums.size(); r++) {
            if (seen.count(nums[r]) && r - seen[nums[r]] <= k) {
                return true;
            }
            seen[nums[r]] = r;
        }
        return false;
    }
};