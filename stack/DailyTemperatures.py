class Solution:
    # O(n^2) Solution
    def dailyTemperaturesO2(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        temp = []

        for i in range(len(temperatures)):
            for j in range(i + 1, len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    res[i] = len(temp) + 1
                    break
                else:
                    temp.append(temperatures[j])
            temp = []

        return res

    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        temps = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()
                temps[stackInd] = i - stackInd
            stack.append([t, i])
        return temps
