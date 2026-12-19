from domain.direction import Direction
from domain.state.invalid_state_transition_exception import InvalidStateTransitionException

from repository.intersection_repository import IntersectionRepository
from repository.emergency_repository import EmergencyRepository
from repository.traffic_repository import TrafficRepository
from repository.timing_repository import TimingRepository

from service.intersection_service import IntersectionService
from service.emergency_service import EmergencyService
from service.traffic_service import TrafficService
from service.timing_service import TimingService

from controller.intersection_controller import IntersectionController
from controller.emergency_controller import EmergencyController
from controller.traffic_controller import TrafficController
from controller.timing_controller import TimingController


def run_simulation() -> None:
    print("\n--- 1. Initializing Repositories, Services, and Controllers ---")
    intersection_repo = IntersectionRepository()
    emergency_repo = EmergencyRepository()
    traffic_repo = TrafficRepository()
    timing_repo = TimingRepository()

    intersection_service = IntersectionService(intersection_repo, timing_repo)
    emergency_service = EmergencyService(emergency_repo, intersection_repo, intersection_service)
    traffic_service = TrafficService(traffic_repo)
    timing_service = TimingService(timing_repo, traffic_repo)

    intersection_controller = IntersectionController(intersection_service)
    emergency_controller = EmergencyController(emergency_service)
    traffic_controller = TrafficController(traffic_service)
    timing_controller = TimingController(timing_service)

    print("\n--- 2. Creating Intersection & Starting Automatic Cycle ---")
    intersection_id = 1
    intersection_controller.create_intersection(intersection_id, "Main St & 1st Ave")
    intersection_controller.start_cycle(intersection_id)
    intersection_controller.display_status(intersection_id)

    print("\n--- 3. Advancing Automatic Cycle (NORTH -> EAST) ---")
    intersection_controller.advance_cycle(intersection_id)
    intersection_controller.display_status(intersection_id)

    print("\n--- 4. Demonstrating State Pattern (Invalid Transition Blocked) ---")
    intersection = intersection_controller.get_intersection(intersection_id)
    east_light = intersection.get_traffic_light(Direction.EAST)
    try:
        print("Attempting invalid transition: EAST (GREEN) -> RED directly...")
        east_light.turn_red()
    except InvalidStateTransitionException as exc:
        print(f"Caught expected exception: {exc}")

    print("\n--- 5. Vehicle Counting & Dynamic Timing Adjustment ---")
    traffic_controller.update_vehicle_count(Direction.SOUTH, 35)
    timing_controller.enable_dynamic_timing(intersection_id, Direction.SOUTH, True)
    timing_controller.adjust_timing_based_on_traffic(intersection_id, Direction.SOUTH)

    all_timings = timing_repo.get_all_timings_for_intersection(intersection_id)
    south_timing = timing_controller.get_signal_timing(intersection_id, Direction.SOUTH)
    red_duration = south_timing.calculate_red_duration(all_timings)
    print(f"Calculated RED duration for SOUTH: {red_duration}s")

    print("\n--- 6. Emergency Vehicle Priority Request (WEST) ---")
    emergency_controller.request_emergency(intersection_id, Direction.WEST, duration=30)
    intersection_controller.display_status(intersection_id)

    print("\n--- 7. Ending Emergency & Resuming Automatic Cycle ---")
    emergency_controller.end_emergency(intersection_id)
    intersection_controller.display_status(intersection_id)


if __name__ == "__main__":
    run_simulation()
