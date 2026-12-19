from typing import Dict, List, Optional
from domain.direction import Direction
from domain.signal_timing import SignalTiming


class TimingRepository:
    """In-memory data access layer for signal timings."""

    def __init__(self):
        self._signal_timings: Dict[str, SignalTiming] = {}  # Key: intersectionId-direction
        print("TimingRepository initialized")

    def _key(self, intersection_id: int, direction: Direction) -> str:
        return f"{intersection_id}-{direction.name}"

    def initialize_default_timings(self, intersection_id: int) -> None:
        for direction in Direction:
            timing = SignalTiming(intersection_id, direction)
            self.save_signal_timing(timing)

    def save_signal_timing(self, timing: SignalTiming) -> None:
        key = self._key(timing.get_intersection_id(), timing.get_direction())
        self._signal_timings[key] = timing
        print(
            f"Signal timing saved for intersection {timing.get_intersection_id()}, "
            f"direction {timing.get_direction().name}"
        )

    def get_signal_timing(self, intersection_id: int, direction: Direction) -> Optional[SignalTiming]:
        key = self._key(intersection_id, direction)
        timing = self._signal_timings.get(key)
        if timing is not None:
            print(f"Signal timing found for intersection {intersection_id}, direction {direction.name}")
        else:
            print(f"Signal timing not found for intersection {intersection_id}, direction {direction.name}")
        return timing

    def get_all_timings_for_intersection(self, intersection_id: int) -> List[SignalTiming]:
        return [
            t for t in self._signal_timings.values()
            if t.get_intersection_id() == intersection_id
        ]

    def update_signal_timing(self, intersection_id: int, direction: Direction, green_duration: int) -> None:
        key = self._key(intersection_id, direction)
        timing = self._signal_timings.get(key)
        if timing is not None:
            timing.update_timing(green_duration)
        else:
            print(f"Signal timing not found for intersection {intersection_id}, direction {direction.name}")
