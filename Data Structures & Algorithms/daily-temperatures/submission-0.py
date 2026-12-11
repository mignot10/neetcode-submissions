from typing import List


class Solution:

  def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
    res = [0] * len(temperatures)
    stack: List[int] = []  # Stores indices with decreasing temperatures

    for i, temp in enumerate(temperatures):
      while stack and temp > temperatures[stack[-1]]:
        prev_idx = stack.pop()
        res[prev_idx] = i - prev_idx
      stack.append(i)

    return res