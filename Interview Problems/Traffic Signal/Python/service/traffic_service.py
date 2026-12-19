from domain.direction import Direction
from repository.traffic_repository import TrafficRepository


class TrafficService:
    """Service for tracking vehicle counts at each approach."""

    def __init__(self, traffic_repository: TrafficRepository):
        self._traffic_repository = traffic_repository
        print("TrafficService initialized")

    def update_vehicle_count(self, direction: Direction, count: int) -> None:
        self._traffic_repository.update_count(direction, count)

    def get_vehicle_count(self, direction: Direction) -> int:
        return self._traffic_repository.get_count(direction)
