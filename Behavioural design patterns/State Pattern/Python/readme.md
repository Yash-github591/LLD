# State Design Pattern

## Introduction

The **State Design Pattern** is a behavioral design pattern that allows an object to **change its behavior when its internal state changes**.

Instead of using large conditional statements (if-else or switch), the behavior is delegated to different **state objects**, making the code more modular and maintainable.

The object appears to change its class dynamically as its state changes.

---

## Key Components

1. **Context**  
   Maintains a reference to the current state and delegates behavior to it.

2. **State Interface**  
   Declares common methods (`next()`, `cancel()`) that all concrete states must implement.

3. **Concrete States**  
   Implement specific behavior for each state and handle transitions between states.

---

## Problem it Solves

Without the State Pattern, behavior is often controlled using multiple conditional statements:

```python
if state == "OrderPlaced":
    # do something
elif state == "Preparing":
    # do something else
```

Issues:

- Hard to maintain and extend
- Violates Open/Closed Principle
- Business logic scattered across conditions
- Difficult to manage complex state transitions

---

## How State Pattern Helps

The State Pattern moves state-specific behavior into separate classes.

```python
order.next()
order.cancel()
```

Key idea:

- Context delegates work to current state
- Each state decides what happens next
- State transitions are handled internally

Benefits:

- Eliminates complex conditional logic
- Encapsulates behavior per state
- Makes transitions explicit and organized
- Improves scalability and readability

---

## Structure

### 1. State Interface

Defines behavior common to all states.

```python
from abc import ABC, abstractmethod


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
```

---

### 2. Concrete States

Each state implements behavior and transitions.

```python
class OrderPlacedState(OrderState):
    def next(self, order_context):
        print("Transitioning from Order Placed to Preparing state")
        order_context.set_state(PreparingState())

    def cancel(self, order_context):
        print("Cancelling the order from Order Placed state")
        order_context.set_state(CancelledState())

    def get_state_name(self):
        return "Order Placed"
```

```python
class PreparingState(OrderState):
    def next(self, order_context):
        print("Transitioning from Preparing to Out For Delivery State.")
        order_context.set_state(OutForDeliveryState())

    def cancel(self, order_context):
        print("Cancelling the order from Preparing State.")
        order_context.set_state(CancelledState())

    def get_state_name(self):
        return "Preparing"
```

```python
class OutForDeliveryState(OrderState):
    def next(self, order_context):
        print("Transitioning from Out For Delivery to Delivered State.")
        order_context.set_state(DeliveredState())

    def cancel(self, order_context):
        print("Cannot cancel the order from Out For Delivery State.")

    def get_state_name(self):
        return "Out For Delivery"
```

```python
class DeliveredState(OrderState):
    def next(self, order_context):
        print("Order is already delivered. No further transitions.")

    def cancel(self, order_context):
        print("Cannot cancel the order. It is already delivered.")

    def get_state_name(self):
        return "Delivered"
```

```python
class CancelledState(OrderState):
    def next(self, order_context):
        print("Order is cancelled. No further transitions.")

    def cancel(self, order_context):
        print("Order is already cancelled. No further cancellations.")

    def get_state_name(self):
        return "Cancelled"
```

---

### 3. Context Class

Maintains the current state and delegates behavior.

```python
class OrderContext:
    def __init__(self):
        self.current_state = OrderPlacedState()

    def set_state(self, state):
        self.current_state = state

    def next(self):
        self.current_state.next(self)

    def cancel(self):
        self.current_state.cancel(self)

    def get_state_name(self):
        return self.current_state.get_state_name()
```

---

## Example Flow

```python
order = OrderContext()

order.next()    # OrderPlaced -> Preparing
order.next()    # Preparing -> OutForDelivery
order.cancel()  # OutForDelivery remains OutForDelivery
```

Execution steps:

1. Order starts in **OrderPlacedState**
2. Calling `next()` moves it to **PreparingState**
3. Another `next()` moves it to **OutForDeliveryState**
4. Calling `cancel()` does not transition because the order is already out for delivery
5. Each state controls its own transitions

---

## State Transitions (Food Delivery Example)

| Current State  | Action | Next State     |
| -------------- | ------ | -------------- |
| OrderPlaced    | next   | Preparing      |
| OrderPlaced    | cancel | Cancelled      |
| Preparing      | next   | OutForDelivery |
| Preparing      | cancel | Cancelled      |
| OutForDelivery | next   | Delivered      |
| OutForDelivery | cancel | Not Allowed    |
| Delivered      | any    | No Change      |
| Cancelled      | any    | No Change      |

---

## State vs Strategy Pattern

Both **State** and **Strategy** are behavioral design patterns and have a similar structure, but their **intent and usage are different**.

### 🔹 Key Differences

| Feature             | State Pattern                           | Strategy Pattern                     |
| ------------------- | --------------------------------------- | ------------------------------------ |
| **Intent**          | Change behavior based on internal state | Choose algorithm at runtime          |
| **Focus**           | State transitions                       | Algorithm selection                  |
| **Control**         | State itself decides next transition    | Client decides which strategy to use |
| **Behavior Change** | Automatic (based on state)              | Manual (set by client)               |
| **Relationship**    | States are tightly coupled              | Strategies are independent           |
| **Example**         | Order lifecycle (Placed → Delivered)    | Sorting (QuickSort, MergeSort)       |

---

### 🔹 Code Perspective

#### State Pattern

```python
order.next()   # State internally decides next behavior
```

- Behavior changes automatically
- Logic is inside state classes

#### Strategy Pattern

```python
context.set_strategy(ConcreteStrategy())
context.execute()
```

- Client chooses the strategy
- No internal transitions

---

### 🔹 When to Use Which

**Use State Pattern when:**

- Object behavior depends on its state
- State transitions are important
- You want to eliminate complex conditionals

**Use Strategy Pattern when:**

- You need multiple interchangeable algorithms
- Client should control behavior selection
- No state transitions are required

---

## When to Use

- When an object’s behavior depends on its state
- When there are many conditional statements based on state
- When transitions between states are well-defined
- When you want to follow the Open/Closed Principle

---

## Advantages

- Removes complex conditional logic
- Encapsulates state-specific behavior
- Makes code more readable and maintainable
- Easy to add new states without modifying existing code
- Promotes Single Responsibility Principle

---

## Disadvantages

- Increases number of classes
- Slightly more complex structure
- Can be overkill for simple state logic

---

## Summary

The State Design Pattern allows an object to **change its behavior dynamically** by delegating responsibilities to different state classes.

It replaces conditional logic with polymorphism and is ideal for systems where **state transitions drive behavior**, while Strategy is better suited for **choosing algorithms independently**.
