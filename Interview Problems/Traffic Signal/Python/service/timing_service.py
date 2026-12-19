from typing import Optional
from domain.direction import Direction
from domain.signal_timing import SignalTiming
from repository.timing_repository import TimingRepository
from repository.traffic_repository import TrafficRepository


class TimingService:
    """Service for configuring and dynamically adjusting signal timings."""

    def __init__(
        self,
        timing_repository: TimingRepository,
        traffic_repository: TrafficRepository,
    ):
        self._timing_repository = timing_repository
        self._traffic_repository = traffic_repository
        print("TimingService initialized")

    def set_signal_timing(self, intersection_id: int, direction: Direction, green_duration: int) -> None:
        self._timing_repository.update_signal_timing(intersection_id, direction, green_duration)

    def enable_dynamic_timing(self, intersection_id: int, direction: Direction, enable: bool) -> None:
        timing = self._timing_repository.get_signal_timing(intersection_id, direction)
        if timing:
            timing.set_dynamic(enable)

    def get_signal_timing(self, intersection_id: int, direction: Direction) -> Optional[SignalTiming]:
        return self._timing_repository.get_signal_timing(intersection_id, direction)

    def adjust_timing_based_on_traffic(self, intersection_id: int, direction: Direction) -> None:
        timing = self._timing_repository.get_signal_timing(intersection_id, direction)
        if not timing:
            return
        if not timing.is_dynamic():
            print(f"Dynamic timing is disabled for intersection {intersection_id}, direction {direction.name}")
            return

        vehicle_count = self._traffic_repository.get_count(direction)
        optimal_green = self.calculate_optimal_green_duration(vehicle_count)
        self._timing_repository.update_signal_timing(intersection_id, direction, optimal_green)
        print(
            f"Dynamic timing adjusted for {direction.name} (vehicles={vehicle_count}): "
            f"new green duration = {optimal_green}s"
        )

    def calculate_optimal_green_duration(self, vehicle_count: int) -> int:
        """Compute optimal green light duration (15s to 90s) based on vehicle count."""
        if vehicle_count <= 5:
            return 20
        elif vehicle_count <= 15:
            return 45
        elif vehicle_count <= 30:
            return 65
        else:
            return 90
