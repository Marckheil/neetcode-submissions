class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {};
        res = []
        for i, v in enumerate(nums):
            need = target - v
            if need in seen:
                return [seen[need], i]
            seen[v] = i
        return -1
            # i.e. stores [0: 4]

        
        