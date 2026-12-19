import time
from domain.direction import Direction


class IntersectionCycle:
    """Tracks automatic phase cycling (NORTH -> EAST -> SOUTH -> WEST) and pause/resume timing."""

    PHASE_ORDER = [Direction.NORTH, Direction.EAST, Direction.SOUTH, Direction.WEST]

    def __init__(self, intersection_id: int):
        self._intersection_id: int = intersection_id
        self._current_phase: int = 0  # 0=NORTH, 1=EAST, 2=SOUTH, 3=WEST
        self._is_paused: bool = False
        self._paused_at_phase: int = 0
        self._phase_start_time: int = int(time.time() * 1000)
        self._pause_start_time: int = 0
        self._total_pause_time: int = 0
        print(f"Intersection cycle created for intersection: {intersection_id}")

    def get_intersection_id(self) -> int:
        return self._intersection_id

    def get_current_phase(self) -> int:
        return self._current_phase

    def get_current_direction(self) -> Direction:
        return self.PHASE_ORDER[self._current_phase]

    def is_paused(self) -> bool:
        return self._is_paused

    def get_paused_at_phase(self) -> int:
        return self._paused_at_phase

    def get_phase_start_time(self) -> int:
        return self._phase_start_time

    def pause(self) -> None:
        if not self._is_paused:
            self._is_paused = True
            self._paused_at_phase = self._current_phase
            self._pause_start_time = int(time.time() * 1000)
            print(f"Cycle paused at phase {self._paused_at_phase} ({self.get_current_direction().name})")

    def resume(self) -> None:
        if self._is_paused:
            now = int(time.time() * 1000)
            self._total_pause_time += (now - self._pause_start_time)
            self._is_paused = False
            self._current_phase = self._paused_at_phase
            print(f"Cycle resumed at phase {self._current_phase} ({self.get_current_direction().name})")

    def next_phase(self) -> Direction:
        self._current_phase = (self._current_phase + 1) % len(self.PHASE_ORDER)
        self._phase_start_time = int(time.time() * 1000)
        self._total_pause_time = 0
        return self.get_current_direction()

    def get_phase_elapsed_time(self) -> int:
        """Get elapsed time in current phase in ms (excluding pause time)."""
        if self._is_paused:
            return self._pause_start_time - self._phase_start_time - self._total_pause_time
        return int(time.time() * 1000) - self._phase_start_time - self._total_pause_time
