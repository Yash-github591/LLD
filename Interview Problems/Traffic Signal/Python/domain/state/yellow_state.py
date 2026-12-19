from domain.state.traffic_light_state import TrafficLightState
from domain.state.invalid_state_transition_exception import InvalidStateTransitionException


class YellowState(TrafficLightState):
    """Concrete state for YELLOW traffic light."""

    def turn_green(self, traffic_light) -> None:
        raise InvalidStateTransitionException("YELLOW", "GREEN")

    def turn_yellow(self, traffic_light) -> None:
        print(f"Traffic light {traffic_light.get_direction().name} is already YELLOW")

    def turn_red(self, traffic_light) -> None:
        from domain.state.red_state import RedState
        traffic_light.set_state(RedState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from YELLOW to RED")

    def turn_off(self, traffic_light) -> None:
        from domain.state.off_state import OffState
        traffic_light.set_state(OffState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from YELLOW to OFF")

    def get_state_name(self) -> str:
        return "YELLOW"

    def can_transition_to(self, new_state: TrafficLightState) -> bool:
        return new_state.get_state_name() in ("RED", "OFF", "YELLOW")
