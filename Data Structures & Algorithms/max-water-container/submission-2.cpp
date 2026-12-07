class Solution {
public:
    int maxArea(vector<int>& heights) {
        int l = 0;
        int r = (int)heights.size() - 1;

        int maxVol = 0;

        while (l < r) {
            int pillar = min(heights[l], heights[r]);
            int vol = pillar * (r-l);
            maxVol = max(maxVol, vol);
            if (heights[l] <= heights[r]) {
                l++;
            } else {
                r--;
            }

        }
        return maxVol;
    }
};
