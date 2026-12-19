from typing import Optional
from domain.direction import Direction
from domain.intersection import Intersection
from domain.intersection_cycle import IntersectionCycle
from repository.intersection_repository import IntersectionRepository
from repository.timing_repository import TimingRepository


class IntersectionService:
    """Core business logic for intersection management and automatic phase cycling."""

    def __init__(
        self,
        intersection_repository: IntersectionRepository,
        timing_repository: TimingRepository,
    ):
        self._intersection_repository = intersection_repository
        self._timing_repository = timing_repository
        print("IntersectionService initialized")

    def create_intersection(self, intersection_id: int, name: str) -> None:
        if self._intersection_repository.exists(intersection_id):
            print(f"Intersection with ID {intersection_id} already exists")
            return

        intersection = Intersection(intersection_id, name)
        self._intersection_repository.save(intersection)

        # Initialize default signal timings
        self._timing_repository.initialize_default_timings(intersection_id)

        # Create cycle for the intersection
        cycle = IntersectionCycle(intersection_id)
        self._intersection_repository.update_cycle(intersection_id, cycle)

        print(f"Intersection created successfully: {name} (ID: {intersection_id})")

    def get_intersection(self, intersection_id: int) -> Optional[Intersection]:
        intersection = self._intersection_repository.find_by_id(intersection_id)
        if intersection is None:
            print(f"Intersection not found: {intersection_id}")
        return intersection

    def get_cycle(self, intersection_id: int) -> Optional[IntersectionCycle]:
        return self._intersection_repository.get_cycle(intersection_id)

    def start_automatic_cycle(self, intersection_id: int) -> None:
        intersection = self.get_intersection(intersection_id)
        cycle = self.get_cycle(intersection_id)
        if not intersection or not cycle:
            return

        if intersection.is_emergency_mode():
            print(f"Cannot start automatic cycle: intersection {intersection_id} is in emergency mode")
            return

        current_dir = cycle.get_current_direction()
        print(f"Starting automatic cycle for intersection {intersection_id} at phase {current_dir.name}")
        intersection.set_all_signals_to_red()
        intersection.set_signal_to_green(current_dir)

    def advance_cycle_phase(self, intersection_id: int) -> None:
        """Advance to the next phase: current GREEN -> YELLOW -> RED, next RED -> GREEN."""
        intersection = self.get_intersection(intersection_id)
        cycle = self.get_cycle(intersection_id)
        if not intersection or not cycle:
            return

        if cycle.is_paused() or intersection.is_emergency_mode():
            print(f"Cycle is paused/emergency for intersection {intersection_id}; skipping phase advance")
            return

        current_dir = cycle.get_current_direction()
        print(f"Completing phase {current_dir.name} for intersection {intersection_id}")
        intersection.set_signal_to_yellow(current_dir)
        intersection.set_signal_to_red(current_dir)

        next_dir = cycle.next_phase()
        print(f"Activating next phase {next_dir.name} for intersection {intersection_id}")
        intersection.set_signal_to_green(next_dir)

    def pause_cycle(self, intersection_id: int) -> None:
        intersection = self.get_intersection(intersection_id)
        cycle = self.get_cycle(intersection_id)
        if intersection and cycle:
            cycle.pause()
            intersection.set_cycle_paused(True)

    def resume_cycle(self, intersection_id: int) -> None:
        intersection = self.get_intersection(intersection_id)
        cycle = self.get_cycle(intersection_id)
        if intersection and cycle:
            cycle.resume()
            intersection.set_cycle_paused(False)
            current_dir = cycle.get_current_direction()
            intersection.set_signal_to_green(current_dir)

    def set_all_signals_to_red(self, intersection_id: int) -> None:
        intersection = self.get_intersection(intersection_id)
        if intersection:
            intersection.set_all_signals_to_red()

    def emergency_set_all_signals_to_red(self, intersection_id: int) -> None:
        intersection = self.get_intersection(intersection_id)
        if intersection:
            print(f"Emergency: transitioning all signals to RED for intersection {intersection_id}")
            intersection.set_all_signals_to_red()

    def set_signal_to_green(self, intersection_id: int, direction: Direction) -> None:
        intersection = self.get_intersection(intersection_id)
        if intersection:
            intersection.set_signal_to_green(direction)

    def set_signal_to_yellow(self, intersection_id: int, direction: Direction) -> None:
        intersection = self.get_intersection(intersection_id)
        if intersection:
            intersection.set_signal_to_yellow(direction)

    def set_signal_to_red(self, intersection_id: int, direction: Direction) -> None:
        intersection = self.get_intersection(intersection_id)
        if intersection:
            intersection.set_signal_to_red(direction)

    def set_signal_to_off(self, intersection_id: int, direction: Direction) -> None:
        intersection = self.get_intersection(intersection_id)
        if intersection:
            intersection.set_signal_to_off(direction)
