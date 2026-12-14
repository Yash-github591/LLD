# State Design Pattern is allows an object to alter its behavior when its internal
# state changes. The object will appear to change its class.
#
# This pattern is used when an object needs to change its behavior at runtime depending
# on its state. It helps to avoid large conditional statements and promotes better
# organization of code by encapsulating state-specific behavior in separate classes.

from abc import ABC, abstractmethod


# OrderState Interface for defining the behavior of different states
class OrderState(ABC):
    @abstractmethod
    def next(self, order_context):
        pass  # Transition to the next state

    @abstractmethod
    def cancel(self, order_context):
        pass  # Cancel the order

    @abstractmethod
    def get_state_name(self):
        pass  # Get the name of the current state


# OrderContext class that maintains a reference to the current state and delegates behavior to it
class OrderContext:
    # Constructor to initialize the order context with the initial state
    def __init__(self):
        self.current_state = OrderPlacedState()  # Reference to the current state

    # Method to set the current state
    def set_state(self, state):
        # In Java, garbage collection handles memory, so we just overwrite the reference
        self.current_state = state

    # Method to transition to next state
    def next(self):
        self.current_state.next(self)

    # Method to cancel the order
    def cancel(self):
        self.current_state.cancel(self)

    # Method to get the name of the current state
    def get_state_name(self):
        return self.current_state.get_state_name()


# Concrete State: OrderPlacedState
class OrderPlacedState(OrderState):
    def next(self, order_context):
        print("Transitioning from Order Placed to Preparing state")
        order_context.set_state(PreparingState())

    def cancel(self, order_context):
        print("Cancelling the order from Order Placed state")
        order_context.set_state(CancelledState())

    def get_state_name(self):
        return "Order Placed"


# Concrete State: PreparingState
class PreparingState(OrderState):
    def next(self, order_context):
        print("Transitioning from Preparing to Out For Delivery State.")
        order_context.set_state(OutForDeliveryState())

    def cancel(self, order_context):
        print("Cancelling the order from Preparing State.")
        order_context.set_state(CancelledState())

    def get_state_name(self):
        return "Preparing"


# Concrete State: OutForDeliveryState
class OutForDeliveryState(OrderState):
    def next(self, order_context):
        print("Transitioning from Out For Delivery to Delivered State.")
        order_context.set_state(DeliveredState())

    def cancel(self, order_context):
        print("Cannot cancel the order from Out For Delivery State.")

    def get_state_name(self):
        return "Out For Delivery"


# Concrete State: DeliveredState
class DeliveredState(OrderState):
    def next(self, order_context):
        print("Order is already delivered. No further transitions.")

    def cancel(self, order_context):
        print("Cannot cancel the order. It is already delivered.")

    def get_state_name(self):
        return "Delivered"


# Concrete State: CancelledState
class CancelledState(OrderState):
    def next(self, order_context):
        print("Order is cancelled. No further transitions.")

    def cancel(self, order_context):
        print("Order is already cancelled. No further cancellations.")

    def get_state_name(self):
        return "Cancelled"


# Main class to demonstrate the State Design Pattern
def main():
    order = OrderContext()  # Create an order context
    print("Current State: " + order.get_state_name())  # Output: Order Placed

    order.next()  # Transition to Preparing State
    print("Current State: " + order.get_state_name())  # Output: Preparing

    order.next()  # Transition to Out For Delivery State
    print("Current State: " + order.get_state_name())  # Output: Out For Delivery

    order.cancel()  # Cancel the order from Out For Delivery State
    print("Current State: " + order.get_state_name())  # Output: Cannot cancel...

    order.next()  # Transition to Delivered State
    print("Current State: " + order.get_state_name())  # Output: Delivered

    order.cancel()  # Attempt to cancel the order from Delivered State
    print("Current State: " + order.get_state_name())  # Output: Cannot cancel...


if __name__ == "__main__":
    main()