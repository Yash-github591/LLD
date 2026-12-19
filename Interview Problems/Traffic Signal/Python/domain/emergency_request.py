import time
from domain.direction import Direction


class EmergencyRequest:
    """Represents an emergency vehicle priority request at an intersection."""

    def __init__(self, request_id: int, intersection_id: int, direction: Direction, duration: int):
        self._id: int = request_id
        self._intersection_id: int = intersection_id
        self._direction: Direction = direction
        self._duration: int = duration
        self._is_active: bool = True
        self._request_time: int = int(time.time() * 1000)
        print(
            f"Emergency request created: ID={request_id}, Intersection={intersection_id}, "
            f"Direction={direction.name}, Duration={duration}s"
        )

    def get_id(self) -> int:
        return self._id

    def get_intersection_id(self) -> int:
        return self._intersection_id

    def get_direction(self) -> Direction:
        return self._direction

    def get_duration(self) -> int:
        return self._duration

    def is_active(self) -> bool:
        return self._is_active

    def get_request_time(self) -> int:
        return self._request_time

    def set_active(self, active: bool) -> None:
        self._is_active = active
        status = "activated" if active else "deactivated"
        print(f"Emergency request {self._id} {status}")

    def set_duration(self, duration: int) -> None:
        self._duration = duration
        print(f"Emergency request {self._id} duration updated to {duration}s")
