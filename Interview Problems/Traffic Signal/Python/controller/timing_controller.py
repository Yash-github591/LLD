from typing import Optional
from domain.direction import Direction
from domain.signal_timing import SignalTiming
from service.timing_service import TimingService


class TimingController:
    """Controller for signal timing configuration and dynamic adjustment."""

    def __init__(self, timing_service: TimingService):
        self._timing_service = timing_service
        print("TimingController initialized")

    def set_signal_timing(self, intersection_id: int, direction: Direction, green_duration: int) -> None:
        self._timing_service.set_signal_timing(intersection_id, direction, green_duration)

    def enable_dynamic_timing(self, intersection_id: int, direction: Direction, enable: bool) -> None:
        self._timing_service.enable_dynamic_timing(intersection_id, direction, enable)

    def get_signal_timing(self, intersection_id: int, direction: Direction) -> Optional[SignalTiming]:
        return self._timing_service.get_signal_timing(intersection_id, direction)

    def adjust_timing_based_on_traffic(self, intersection_id: int, direction: Direction) -> None:
        self._timing_service.adjust_timing_based_on_traffic(intersection_id, direction)
