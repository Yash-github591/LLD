from domain.state.traffic_light_state import TrafficLightState
from domain.state.invalid_state_transition_exception import InvalidStateTransitionException


class GreenState(TrafficLightState):
    """Concrete state for GREEN traffic light."""

    def turn_green(self, traffic_light) -> None:
        print(f"Traffic light {traffic_light.get_direction().name} is already GREEN")

    def turn_yellow(self, traffic_light) -> None:
        from domain.state.yellow_state import YellowState
        traffic_light.set_state(YellowState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from GREEN to YELLOW")

    def turn_red(self, traffic_light) -> None:
        raise InvalidStateTransitionException("GREEN", "RED")

    def turn_off(self, traffic_light) -> None:
        from domain.state.off_state import OffState
        traffic_light.set_state(OffState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from GREEN to OFF")

    def get_state_name(self) -> str:
        return "GREEN"

    def can_transition_to(self, new_state: TrafficLightState) -> bool:
        return new_state.get_state_name() in ("YELLOW", "OFF", "GREEN")
