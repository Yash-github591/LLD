from typing import Dict, Optional
from domain.intersection import Intersection
from domain.intersection_cycle import IntersectionCycle
from domain.direction import Direction


class IntersectionRepository:
    """In-memory data access layer for intersections and their cycles."""

    def __init__(self):
        self._intersections: Dict[int, Intersection] = {}
        self._cycles: Dict[int, IntersectionCycle] = {}
        self._next_id: int = 1
        print("IntersectionRepository initialized")

    def exists(self, intersection_id: int) -> bool:
        return intersection_id in self._intersections

    def save(self, intersection: Intersection) -> None:
        self._intersections[intersection.get_id()] = intersection
        print(f"Intersection saved: {intersection.get_id()}")

    def find_by_id(self, intersection_id: int) -> Optional[Intersection]:
        intersection = self._intersections.get(intersection_id)
        if intersection is not None:
            print(f"Intersection found: {intersection_id}")
        else:
            print(f"Intersection not found: {intersection_id}")
        return intersection

    def update_cycle(self, intersection_id: int, cycle: IntersectionCycle) -> None:
        self._cycles[intersection_id] = cycle
        print(f"Cycle updated for intersection: {intersection_id}")

    def get_cycle(self, intersection_id: int) -> Optional[IntersectionCycle]:
        return self._cycles.get(intersection_id)

    def update_emergency_mode(
        self, intersection_id: int, emergency_mode: bool, direction: Optional[Direction]
    ) -> None:
        intersection = self._intersections.get(intersection_id)
        if intersection:
            intersection.set_emergency_mode(emergency_mode)
            intersection.set_emergency_direction(direction)
