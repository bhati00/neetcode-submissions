from typing import List


class Solution:
    def carFleet(self, target: int, positions: List[int], speed: List[int]) -> int:
        if not positions:
            return 0

        pairs = sorted(zip(positions, speed))
        n = len(pairs)

        fleet = 1
        # Lead car of the current fleet (closest to target)
        lead_pos, lead_speed = pairs[n - 1]
        lead_time = (target - lead_pos) / lead_speed

        for i in range(n - 2, -1, -1):
            pos, spd = pairs[i]
            arrival_time = (target - pos) / spd

            # If this car arrives at or before the fleet ahead, it catches up
            # and is capped at the fleet's arrival time (does not form a new fleet).
            if arrival_time <= lead_time:
                continue

            # Otherwise, it can't catch up before target and leads a new fleet.
            fleet += 1
            lead_time = arrival_time

        return fleet