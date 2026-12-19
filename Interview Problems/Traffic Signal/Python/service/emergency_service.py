from typing import Optional
from domain.direction import Direction
from domain.emergency_request import EmergencyRequest
from repository.emergency_repository import EmergencyRepository
from repository.intersection_repository import IntersectionRepository
from service.intersection_service import IntersectionService


class EmergencyService:
    """Core emergency priority management service."""

    def __init__(
        self,
        emergency_repository: EmergencyRepository,
        intersection_repository: IntersectionRepository,
        intersection_service: IntersectionService,
    ):
        self._emergency_repository = emergency_repository
        self._intersection_repository = intersection_repository
        self._intersection_service = intersection_service
        print("EmergencyService initialized")

    def request_emergency(self, intersection_id: int, direction: Direction, duration: int) -> None:
        req_id = self._emergency_repository.get_next_id()
        request = EmergencyRequest(req_id, intersection_id, direction, duration)
        self._emergency_repository.save(request)

        # 1. Pause automatic cycle
        self._intersection_service.pause_cycle(intersection_id)
        # 2. Mark intersection in emergency mode
        self._intersection_repository.update_emergency_mode(intersection_id, True, direction)
        # 3. Transition ALL signals safely to RED
        self._intersection_service.emergency_set_all_signals_to_red(intersection_id)
        # 4. Give emergency direction GREEN
        self._intersection_service.set_signal_to_green(intersection_id, direction)
        print(f"Emergency mode ACTIVE for intersection {intersection_id}: {direction.name} is GREEN for {duration}s")

    def end_emergency(self, intersection_id: int) -> None:
        active_req = self._emergency_repository.get_active_emergency(intersection_id)
        if active_req:
            self._emergency_repository.update_status(active_req.get_id(), False)

        # 1. Transition ALL signals safely to RED
        self._intersection_service.emergency_set_all_signals_to_red(intersection_id)
        # 2. Disable emergency mode
        self._intersection_repository.update_emergency_mode(intersection_id, False, None)
        # 3. Resume cycle from paused phase
        self._intersection_service.resume_cycle(intersection_id)
        print(f"Emergency mode ENDED for intersection {intersection_id}; automatic cycle resumed")

    def get_active_emergency(self, intersection_id: int) -> Optional[EmergencyRequest]:
        return self._emergency_repository.get_active_emergency(intersection_id)
