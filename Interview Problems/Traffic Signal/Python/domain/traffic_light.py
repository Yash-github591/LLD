from domain.direction import Direction
from domain.state.traffic_light_state import TrafficLightState
from domain.state.red_state import RedState


class TrafficLight:
    """Context class using the State Pattern for traffic light transitions."""

    def __init__(self, direction: Direction):
        self._direction: Direction = direction
        self._current_state: TrafficLightState = RedState()  # Start with RED state
        print(f"Traffic light created for direction: {direction.name} in RED state")

    def get_direction(self) -> Direction:
        return self._direction

    def get_current_state(self) -> TrafficLightState:
        return self._current_state

    def get_current_state_name(self) -> str:
        return self._current_state.get_state_name()

    def set_state(self, new_state: TrafficLightState) -> None:
        self._current_state = new_state

    def turn_green(self) -> None:
        self._current_state.turn_green(self)

    def turn_yellow(self) -> None:
        self._current_state.turn_yellow(self)

    def turn_red(self) -> None:
        self._current_state.turn_red(self)

    def turn_off(self) -> None:
        self._current_state.turn_off(self)

    def can_transition_to(self, new_state: TrafficLightState) -> bool:
        return self._current_state.can_transition_to(new_state)
