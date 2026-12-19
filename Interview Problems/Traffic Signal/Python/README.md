# Traffic Signal System — Low-Level Design (LLD) in Python

A clean, modular Python implementation of a **Traffic Signal System** designed using a layered architecture (`Controller -> Service -> Repository -> Domain`) and the **State Design Pattern**.

This repository also serves as a practical blueprint for approaching **Low-Level Design (LLD)** interviews and real-world object-oriented system design.

---

## 1. High-Level Overview of the Traffic Signal System

### Functional Requirements
1. Control traffic signals at a single intersection (4 traffic lights operating as a unit: `NORTH`, `EAST`, `SOUTH`, `WEST`).
2. Manage automatic phase cycling in order: `NORTH -> EAST -> SOUTH -> WEST`.
3. Handle emergency vehicle priority requests by **pausing** the automatic cycle.
4. During an emergency: transition **all** signals safely to `RED`, give the emergency direction `GREEN`, and resume the cycle from the paused phase once the emergency ends.
5. Track vehicle counts at each approach direction.
6. Prevent conflicting signals from being active simultaneously.
7. Support configurable signal durations (`GREEN` configurable, `YELLOW` constant at 3s for safety, `RED` dynamically calculated from other directions).
8. Support dynamic adjustment of signal durations based on real-time traffic counts.

### Edge Cases Handled
- **Invalid signal state transitions** (e.g., `GREEN -> RED` or `RED -> YELLOW` directly) are blocked at runtime by the **State Pattern** (`InvalidStateTransitionException`).
- **Emergency request during an active green signal**: safely transitions `GREEN -> YELLOW -> RED` before giving the emergency direction `GREEN`.
- **Cycle pause/resume**: preserves the exact phase and elapsed time (excluding pause duration) so the intersection resumes cleanly.

---

## 2. Project Structure

```text
TrafficSignalSystem/
├── README.md
├── traffic_signal_simulation.py
├── controller/                       # Entry-point/API layer: accepts external requests and delegates to services
│   ├── emergency_controller.py
│   ├── intersection_controller.py
│   ├── timing_controller.py
│   └── traffic_controller.py
├── domain/                           # Core domain layer: pure business entities, enums, and single-object rules
│   ├── direction.py
│   ├── emergency_request.py
│   ├── intersection.py
│   ├── intersection_cycle.py
│   ├── signal_timing.py
│   ├── traffic_light.py
│   ├── vehicle_counter.py
│   └── state/                        # State Pattern layer: encapsulates valid traffic light states and transitions
│       ├── green_state.py
│       ├── invalid_state_transition_exception.py
│       ├── off_state.py
│       ├── red_state.py
│       ├── traffic_light_state.py
│       └── yellow_state.py
├── repository/                       # Data access layer: manages in-memory storage and retrieval of domain entities
│   ├── emergency_repository.py
│   ├── intersection_repository.py
│   ├── timing_repository.py
│   └── traffic_repository.py
└── service/                          # Business logic layer: orchestrates multi-step workflows across entities and repositories
    ├── emergency_service.py
    ├── intersection_service.py
    ├── timing_service.py
    └── traffic_service.py
```

---

## 3. Running the Simulation

Requires **Python 3.8+** (standard library only, no external dependencies).

```bash
cd TrafficSignalSystem
python3 traffic_signal_simulation.py
```

---

## 4. Guide: How to Approach Low-Level Design (LLD) for Any System

Whether you are designing a Traffic Signal System, a Parking Lot, a Vending Machine, or an Elevator System, following a structured 6-step framework keeps your design clean, extensible, and interview-ready.

### Step 1: Clarify Functional Requirements & Edge Cases
Before writing a single class, define the exact scope:
- **Core features**: What must the system do? (e.g., cycle phases, handle emergencies, adjust timings).
- **Constraints & invariants**: What must *never* happen? (e.g., two conflicting directions being green at the same time; jumping from `GREEN` straight to `RED`).
- **Edge cases**: What happens mid-transition? What if an emergency triggers while a cycle is already running?

### Step 2: Identify Core Entities (Domain Models)
Scan your requirements for **nouns**—these become your core domain entities:
- `Intersection`, `TrafficLight`, `IntersectionCycle`, `SignalTiming`, `VehicleCounter`, `EmergencyRequest`, `Direction` (Enum).
- Choose the right data structures early (e.g., `Dict[Direction, TrafficLight]` instead of a plain list for O(1) lookup by direction).

### Step 3: Map Out Key Flows
Walk through every major user/system interaction step-by-step before coding:
- **Creation Flow**: Create intersection -> initialize 4 lights -> set default timings -> create cycle.
- **Normal Flow**: `NORTH -> EAST -> SOUTH -> WEST`, enforcing `RED -> GREEN -> YELLOW -> RED`.
- **Exception / Priority Flow**: Emergency request -> pause cycle -> safely transition all lights to `RED` -> set emergency direction `GREEN` -> on end, transition to `RED` -> resume cycle.

### Step 4: Structure with Layered Architecture
Separate concerns so each layer has a single responsibility:
1. **Controller Layer**: Accepts external requests, validates/logs input, delegates to services.
2. **Service Layer**: Contains business logic and orchestrates workflows across multiple repositories/entities.
3. **Repository Layer**: Handles data storage and retrieval (in-memory maps here, easily swappable with a database later).
4. **Domain Layer**: Pure business objects, enums, and state machines.

### Step 5: Apply Design Patterns Where They Solve Real Problems
Avoid forcing patterns unnecessarily; use them to eliminate brittle conditionals:
- **State Pattern** (used here in `domain/state/`): Replaces tangled `if/else` chains for signal transitions. Each state (`RedState`, `GreenState`, `YellowState`, `OffState`) encapsulates its own valid transitions and throws `InvalidStateTransitionException` for illegal ones.
- **Dependency Injection**: Services receive repositories via constructors, making the system easy to unit test and extend.
- **Strategy Pattern** *(extension idea)*: Swap different dynamic timing algorithms (e.g., rush-hour vs. night-mode) without changing `TimingService`.

### Step 6: Implement, Simulate, and Verify
- Write clean, readable code with clear naming and type hints.
- Build a simulation driver (`traffic_signal_simulation.py`) that exercises the happy paths **and** explicitly tests edge cases (like catching `InvalidStateTransitionException` and verifying emergency pause/resume).