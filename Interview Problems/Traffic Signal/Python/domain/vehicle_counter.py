import time
from domain.direction import Direction


class VehicleCounter:
    """Tracks vehicle count at a specific approach direction."""

    def __init__(self, direction: Direction):
        self._direction: Direction = direction
        self._count: int = 0
        self._last_update: int = int(time.time() * 1000)
        print(f"Vehicle counter created for direction: {direction.name}")

    def get_direction(self) -> Direction:
        return self._direction

    def get_count(self) -> int:
        return self._count

    def get_last_update(self) -> int:
        return self._last_update

    def set_count(self, count: int) -> None:
        self._count = count
        self._last_update = int(time.time() * 1000)
        print(f"Vehicle count updated for {self._direction.name}: {count}")

    def increment_count(self) -> None:
        self._count += 1
        self._last_update = int(time.time() * 1000)
        print(f"Vehicle count incremented for {self._direction.name}: {self._count}")

    def reset_count(self) -> None:
        self._count = 0
        self._last_update = int(time.time() * 1000)
        print(f"Vehicle count reset for {self._direction.name}")

    def __str__(self) -> str:
        return f"VehicleCounter(direction={self._direction.name}, count={self._count}, lastUpdate={self._last_update})"
