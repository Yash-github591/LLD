from typing import Optional
from domain.direction import Direction
from domain.intersection import Intersection
from service.intersection_service import IntersectionService


class IntersectionController:
    """Main controller for managing intersections and cycles."""

    def __init__(self, intersection_service: IntersectionService):
        self._intersection_service = intersection_service
        print("IntersectionController initialized")

    def create_intersection(self, intersection_id: int, name: str) -> None:
        print(f"Creating intersection: {name} (ID: {intersection_id})")
        self._intersection_service.create_intersection(intersection_id, name)

    def get_intersection(self, intersection_id: int) -> Optional[Intersection]:
        print(f"Getting intersection: {intersection_id}")
        return self._intersection_service.get_intersection(intersection_id)

    def start_cycle(self, intersection_id: int) -> None:
        print(f"Starting cycle for intersection: {intersection_id}")
        self._intersection_service.start_automatic_cycle(intersection_id)

    def advance_cycle(self, intersection_id: int) -> None:
        self._intersection_service.advance_cycle_phase(intersection_id)

    def display_status(self, intersection_id: int) -> None:
        print(f"Displaying status for intersection: {intersection_id}")
        intersection = self._intersection_service.get_intersection(intersection_id)
        cycle = self._intersection_service.get_cycle(intersection_id)
        if intersection is not None:
            print("=== Intersection Status ===")
            print(f"ID: {intersection.get_id()}")
            print(f"Name: {intersection.get_name()}")
            print(f"Emergency Mode: {intersection.is_emergency_mode()}")
            print(f"Cycle Paused: {intersection.is_cycle_paused()}")
            if cycle:
                print(f"Current Phase: {cycle.get_current_direction().name} (phase {cycle.get_current_phase()})")
            print("Signals:")
            for direction in Direction:
                light = intersection.get_traffic_light(direction)
                print(f"  - {direction.name}: {light.get_current_state_name()}")
            print("===========================")
