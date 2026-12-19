from domain.direction import Direction
from service.emergency_service import EmergencyService


class EmergencyController:
    """Controller for emergency vehicle priority requests."""

    def __init__(self, emergency_service: EmergencyService):
        self._emergency_service = emergency_service
        print("EmergencyController initialized")

    def request_emergency(self, intersection_id: int, direction: Direction, duration: int) -> None:
        print(f"Emergency requested at intersection {intersection_id} for {direction.name} ({duration}s)")
        self._emergency_service.request_emergency(intersection_id, direction, duration)

    def end_emergency(self, intersection_id: int) -> None:
        print(f"Ending emergency at intersection {intersection_id}")
        self._emergency_service.end_emergency(intersection_id)
