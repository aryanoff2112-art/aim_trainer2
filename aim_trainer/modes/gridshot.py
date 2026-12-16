import random

from settings import GRIDSHOT_DURATION, GRIDSHOT_TARGET_SIZE
from target import Target
from modes.single_target import SingleTargetMode


class Gridshot(SingleTargetMode):
    """Classic single-target-at-a-time drill: one fixed-size target,
    replaced instantly on hit, for a fixed duration. Isolates raw flick
    speed and click precision rather than timing pressure."""

    name = "Gridshot"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.target_size = GRIDSHOT_TARGET_SIZE
        self.duration = GRIDSHOT_DURATION

    def spawn_target(self):
        left, top, right, bottom = self.bounds()
        x = random.randint(int(left + self.target_size), int(right - self.target_size))
        y = random.randint(int(top + self.target_size), int(bottom - self.target_size))

        target = Target(x, y, self.target_size, growth_rate=0, target_type="normal")
        target.size = self.target_size
        target.grow = False
        self.targets.append(target)

    def hud_extra(self):
        remaining = max(0, self.duration - self.elapsed_time)
        return [f"Time left {int(remaining)}s"]

    def is_finished(self):
        return self.elapsed_time >= self.duration