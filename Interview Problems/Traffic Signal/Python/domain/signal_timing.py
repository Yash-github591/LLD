from typing import List
from domain.direction import Direction


class SignalTiming:
    """Stores configurable and dynamic signal durations for a direction."""

    YELLOW_DURATION: int = 3  # Constant yellow duration for safety (3 seconds)

    def __init__(self, intersection_id: int, direction: Direction):
        self._intersection_id: int = intersection_id
        self._direction: Direction = direction
        self._green_duration: int = 45  # Default 45 seconds
        self._is_dynamic: bool = False
        print(f"Signal timing created for intersection {intersection_id}, direction {direction.name}")

    def get_intersection_id(self) -> int:
        return self._intersection_id

    def get_direction(self) -> Direction:
        return self._direction

    def get_yellow_duration(self) -> int:
        return self.YELLOW_DURATION

    def get_green_duration(self) -> int:
        return self._green_duration

    def is_dynamic(self) -> bool:
        return self._is_dynamic

    def set_green_duration(self, green_duration: int) -> None:
        self._green_duration = green_duration
        print(f"Green duration set to {green_duration} seconds for {self._direction.name}")

    def set_dynamic(self, dynamic: bool) -> None:
        self._is_dynamic = dynamic
        status = "enabled" if dynamic else "disabled"
        print(f"Dynamic timing {status} for {self._direction.name}")

    def update_timing(self, green_duration: int) -> None:
        self._green_duration = green_duration
        print(f"Timing updated for {self._direction.name}: Y={self.YELLOW_DURATION}s, G={green_duration}s")

    def calculate_red_duration(self, all_timings: List["SignalTiming"]) -> int:
        """Calculate red duration = sum of (green + yellow) for all other directions."""
        red_duration = 0
        for timing in all_timings:
            if timing is not None and timing.get_direction() != self._direction:
                red_duration += timing.get_green_duration() + timing.get_yellow_duration()
        return red_duration
