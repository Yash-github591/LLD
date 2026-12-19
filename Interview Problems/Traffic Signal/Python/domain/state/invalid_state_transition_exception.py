class InvalidStateTransitionException(Exception):
    """Raised when an invalid traffic light state transition is attempted."""

    def __init__(self, current_state: str, attempted_transition: str = None):
        if attempted_transition is not None:
            message = f"Invalid transition from {current_state} to {attempted_transition}"
        else:
            message = current_state
        super().__init__(message)
