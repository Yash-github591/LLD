from domain.direction import Direction
from service.traffic_service import TrafficService


class TrafficController:
    """Controller for vehicle count updates and queries."""

    def __init__(self, traffic_service: TrafficService):
        self._traffic_service = traffic_service
        print("TrafficController initialized")

    def update_vehicle_count(self, direction: Direction, count: int) -> None:
        self._traffic_service.update_vehicle_count(direction, count)

    def get_vehicle_count(self, direction: Direction) -> int:
        return self._traffic_service.get_vehicle_count(direction)
