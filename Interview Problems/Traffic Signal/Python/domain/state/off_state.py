from domain.state.traffic_light_state import TrafficLightState


class OffState(TrafficLightState):
    """Concrete state for OFF traffic light."""

    def turn_green(self, traffic_light) -> None:
        from domain.state.green_state import GreenState
        traffic_light.set_state(GreenState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from OFF to GREEN")

    def turn_yellow(self, traffic_light) -> None:
        from domain.state.yellow_state import YellowState
        traffic_light.set_state(YellowState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from OFF to YELLOW")

    def turn_red(self, traffic_light) -> None:
        from domain.state.red_state import RedState
        traffic_light.set_state(RedState())
        print(f"Traffic light {traffic_light.get_direction().name} changed from OFF to RED")

    def turn_off(self, traffic_light) -> None:
        print(f"Traffic light {traffic_light.get_direction().name} is already OFF")

    def get_state_name(self) -> str:
        return "OFF"

    def can_transition_to(self, new_state: TrafficLightState) -> bool:
        return True
