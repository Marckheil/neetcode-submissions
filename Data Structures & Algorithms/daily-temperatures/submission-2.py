class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        if all(temperatures[i] >= temperatures[i + 1] for i in range(len(temperatures) - 1)):
            return result

        for r in range(len(temperatures)):
            count = 0
            for f in range(r, len(temperatures)):
                if temperatures[f] > temperatures[r]:
                    result[r] += count
                    break
                count += 1
        return result
                
                
        