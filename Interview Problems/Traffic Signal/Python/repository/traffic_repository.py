from typing import Dict
from domain.direction import Direction
from domain.vehicle_counter import VehicleCounter


class TrafficRepository:
    """In-memory data access layer for vehicle counts per direction."""

    def __init__(self):
        self._counters: Dict[Direction, VehicleCounter] = {
            direction: VehicleCounter(direction) for direction in Direction
        }
        print("TrafficRepository initialized")

    def update_count(self, direction: Direction, count: int) -> None:
        self._counters[direction].set_count(count)

    def get_count(self, direction: Direction) -> int:
        return self._counters[direction].get_count()
