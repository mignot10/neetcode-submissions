from typing import List


class Solution:

  def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
    # Pair (position, speed) and sort closest to target first
    cars = sorted(zip(position, speed), reverse=True)
    stack: List[float] = []  # Stores arrival time of each distinct fleet

    for pos, spd in cars:
      time_to_target = (target - pos) / spd
      stack.append(time_to_target)

      # If this car arrives at or before the fleet ahead, it merges into it
      if len(stack) >= 2 and stack[-1] <= stack[-2]:
        stack.pop()

    return len(stack)