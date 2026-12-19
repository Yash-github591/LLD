from typing import Dict, Optional
from domain.direction import Direction
from domain.traffic_light import TrafficLight


class Intersection:
    """Core entity representing a 4-way intersection with 4 traffic lights."""

    def __init__(self, intersection_id: int, name: str):
        self._id: int = intersection_id
        self._name: str = name
        self._traffic_lights: Dict[Direction, TrafficLight] = {}
        self._is_emergency_mode: bool = False
        self._emergency_direction: Optional[Direction] = None
        self._is_cycle_paused: bool = False

        for direction in Direction:
            self._traffic_lights[direction] = TrafficLight(direction)

        print(f"Intersection created: {name} (ID: {intersection_id})")

    def get_id(self) -> int:
        return self._id

    def get_name(self) -> str:
        return self._name

    def get_traffic_lights(self) -> Dict[Direction, TrafficLight]:
        return self._traffic_lights

    def get_traffic_light(self, direction: Direction) -> TrafficLight:
        return self._traffic_lights[direction]

    def is_emergency_mode(self) -> bool:
        return self._is_emergency_mode

    def get_emergency_direction(self) -> Optional[Direction]:
        return self._emergency_direction

    def is_cycle_paused(self) -> bool:
        return self._is_cycle_paused

    def set_emergency_mode(self, emergency_mode: bool) -> None:
        self._is_emergency_mode = emergency_mode
        status = "enabled" if emergency_mode else "disabled"
        print(f"Emergency mode {status} for intersection {self._id}")

    def set_emergency_direction(self, emergency_direction: Optional[Direction]) -> None:
        self._emergency_direction = emergency_direction
        dir_name = emergency_direction.name if emergency_direction else "NONE"
        print(f"Emergency direction set to: {dir_name} for intersection {self._id}")

    def set_cycle_paused(self, cycle_paused: bool) -> None:
        self._is_cycle_paused = cycle_paused
        status = "paused" if cycle_paused else "resumed"
        print(f"Cycle {status} for intersection {self._id}")

    def emergency_transition_to_red(self, direction: Direction) -> None:
        """Safely transition a signal to RED following valid state sequence (GREEN -> YELLOW -> RED)."""
        light = self._traffic_lights[direction]
        state_name = light.get_current_state_name()
        if state_name == "GREEN":
            print(f"[Emergency Transition] {direction.name}: GREEN -> YELLOW -> RED")
            light.turn_yellow()
            light.turn_red()
        elif state_name == "YELLOW":
            print(f"[Emergency Transition] {direction.name}: YELLOW -> RED")
            light.turn_red()
        elif state_name == "OFF":
            print(f"[Emergency Transition] {direction.name}: OFF -> RED")
            light.turn_red()
        # If already RED, no action needed

    def set_all_signals_to_red(self) -> None:
        for direction in Direction:
            self.emergency_transition_to_red(direction)

    def set_signal_to_green(self, direction: Direction) -> None:
        self._traffic_lights[direction].turn_green()

    def set_signal_to_yellow(self, direction: Direction) -> None:
        self._traffic_lights[direction].turn_yellow()

    def set_signal_to_red(self, direction: Direction) -> None:
        self._traffic_lights[direction].turn_red()

    def set_signal_to_off(self, direction: Direction) -> None:
        self._traffic_lights[direction].turn_off()
