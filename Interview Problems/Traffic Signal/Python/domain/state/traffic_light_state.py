from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from domain.traffic_light import TrafficLight


class TrafficLightState(ABC):
    """State Pattern interface for traffic light state management."""

    @abstractmethod
    def turn_green(self, traffic_light: "TrafficLight") -> None:
        pass

    @abstractmethod
    def turn_yellow(self, traffic_light: "TrafficLight") -> None:
        pass

    @abstractmethod
    def turn_red(self, traffic_light: "TrafficLight") -> None:
        pass

    @abstractmethod
    def turn_off(self, traffic_light: "TrafficLight") -> None:
        pass

    @abstractmethod
    def get_state_name(self) -> str:
        pass

    @abstractmethod
    def can_transition_to(self, new_state: "TrafficLightState") -> bool:
        pass
