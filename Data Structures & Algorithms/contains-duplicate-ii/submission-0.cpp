class Solution {
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) {
        int l = 0;
        for (int r = 1; r<nums.size(); r++) {
            if (nums[l]==nums[r] && abs(l-r) <= k) {
                return true;
            }
        }
        return false;
        
    }
};