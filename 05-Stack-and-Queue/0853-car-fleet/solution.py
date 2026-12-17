class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # Pair positions with speeds and sort by position descending (farther cars first)
        cars = sorted(zip(position, speed), key=lambda x: -x[0])
        stack = []  # will store arrival times of leading fleets
        for pos, spd in cars:
            time = (target - pos) / spd  # time to reach target
            # If this car cannot catch up to the fleet ahead, it starts a new fleet
            if not stack or time > stack[-1]:
                stack.append(time)
        return len(stack)
