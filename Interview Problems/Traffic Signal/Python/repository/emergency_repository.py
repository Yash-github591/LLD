from typing import Dict, Optional
from domain.emergency_request import EmergencyRequest


class EmergencyRepository:
    """In-memory data access layer for emergency requests."""

    def __init__(self):
        self._emergency_requests: Dict[int, EmergencyRequest] = {}
        self._next_id: int = 1
        print("EmergencyRepository initialized")

    def get_next_id(self) -> int:
        req_id = self._next_id
        self._next_id += 1
        return req_id

    def save(self, request: EmergencyRequest) -> None:
        self._emergency_requests[request.get_id()] = request
        print(f"Emergency request saved: {request.get_id()}")

    def get_active_emergency(self, intersection_id: int) -> Optional[EmergencyRequest]:
        for request in self._emergency_requests.values():
            if request.get_intersection_id() == intersection_id and request.is_active():
                print(f"Active emergency found for intersection: {intersection_id}")
                return request
        print(f"No active emergency found for intersection: {intersection_id}")
        return None

    def update_status(self, request_id: int, is_active: bool) -> None:
        request = self._emergency_requests.get(request_id)
        if request is not None:
            request.set_active(is_active)
            print(f"Emergency request status updated: {request_id} -> {is_active}")
        else:
            print(f"Emergency request not found: {request_id}")
