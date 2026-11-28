class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # monotonic stack (decreasing) -> [temp, ind]

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                tempStack, indStack = stack.pop()
                res[indStack] = i - indStack
            stack.append([temp, i])
        
        return res