from domain.state.traffic_light_state import TrafficLightState
from domain.state.invalid_state_transition_exception import InvalidStateTransitionException


class RedState(TrafficLightState):
    """Concrete state for RED traffic light."""

    def turn_green(self, traffic_light) -> None:
        from domain.state.green_state import GreenState
        traffic_light.set_state(GreenState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from RED to GREEN")

    def turn_yellow(self, traffic_light) -> None:
        raise InvalidStateTransitionException("RED", "YELLOW")

    def turn_red(self, traffic_light) -> None:
        print(f"Traffic light {traffic_light.get_direction().name} is already RED")

    def turn_off(self, traffic_light) -> None:
        from domain.state.off_state import OffState
        traffic_light.set_state(OffState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from RED to OFF")

    def get_state_name(self) -> str:
        return "RED"

    def can_transition_to(self, new_state: TrafficLightState) -> bool:
        return new_state.get_state_name() in ("GREEN", "OFF", "RED")
