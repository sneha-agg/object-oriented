# Robot Engineering Project

## Overview
This project simulates different types of robots using **Object-Oriented Programming (OOP)** concepts in Python.  
It demonstrates the use of **abstraction**, **inheritance**, **polymorphism**, and **encapsulation** through a modular and extensible robot system.

The goal is to showcase how different robot types can share common functionality while implementing their own unique behaviors.

---

## Features
- Abstract base class `Robot` defining shared robot behavior and structure.
- Specialized subclasses such as:
  - `PioneerRobot` – simulates an exploration-type robot.
  - `MusicRobot` – performs musical functions using instruments.
- Support for **instrument modules** (`InstrumentBase`, `Guitar`).
- **Upgrade Pack System** — allows extending robot performance (e.g., `BatteryUpgrade`).
- Unit tests implemented with **pytest** for key classes and methods.
- Follows **SOLID principles** and promotes maintainable code design.

---

## Project Structure
```
robot_engineering_project/
│
├── main.py
├── README.md
│
├── robots/
│   ├── robot_base.py
│   ├── pioneer_robot.py
│   ├── music_robot.py
│   └── instruments/
│       ├── instrument_base.py
│       └── guitar.py
│
├── upgrades/
│   └── battery_upgrade.py
│
└── tests/
    └── test_pioneer_robot.py
```

---

## Class Design

### Base Class
`Robot` (in `robot_base.py`)
- Abstract base class defining common attributes (e.g., name, model, power level)
- Includes abstract methods such as `perform_task()` implemented by subclasses

### Derived Classes
- **`PioneerRobot`** — focuses on exploration and navigation
- **`MusicRobot`** — interacts with instruments to play sounds or music

### Composition Example
`MusicRobot` uses `InstrumentBase` and its subclass `Guitar` to demonstrate composition and modularity.

### Upgrade System
`BatteryUpgrade` modifies robot energy capacity or efficiency, demonstrating encapsulation and dynamic behavior change.

---

## Inheritance Structure (Diagram)
```text
                ┌────────────────────┐
                │      Robot         │
                │ (Abstract Class)   │
                └─────────┬──────────┘
                          │
        ┌─────────────────┴───────────────────┐
        │                                     │
 PIONEER ROBOT                          MUSIC ROBOT
                                                │
                                                ▼
                                        InstrumentBase
                                                │
                                                ▼
                                              Guitar
```

---

## How to Run
1. Clone or download the repository.
2. Open a terminal in the project directory.
3. Run the main module:
   ```bash
   python main.py
   ```

---

## How to Test
The project uses **pytest** for unit testing.

To run all tests:
```bash
pytest
```

Make sure you have pytest installed:
```bash
pip install pytest
```

---

## Requirements
- Python 3.10 or later  
- pytest (for testing)

Install dependencies (if required):
```bash
pip install -r requirements.txt
```

---

## Design Principles Demonstrated
- **Abstraction** – Implemented via the abstract `Robot` base class.
- **Inheritance** – Derived classes extend the `Robot` base.
- **Polymorphism** – Subclasses override the base abstract method `perform_task()`.
- **Encapsulation** – Each class manages its own data and behavior internally.
- **SOLID Principles** – Classes are single-responsibility, extendable, and maintainable.

---

## Submitted By
**Student Name:**  Sneha
**Course:** COMP 1046
**Submission Date:** 10 November 2025  

---

## License
This project is created for educational purposes and assessment submission only.
