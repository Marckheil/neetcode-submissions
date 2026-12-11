class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        for r in range(len(temperatures)):
            count = 0
            for f in range(r, len(temperatures)):
                if temperatures[f] > temperatures[r]:
                    result[r] += count
                    break
                count += 1
        return result
                
                
        