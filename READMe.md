# README

## Assignment Overview

This Assignment demonstrates object-oriented programming concepts in Python, including class design, encapsulation, inheritance, and polymorphism.

---

## Assignment 1: Design Your Own Class

- **Superhero Class:**  
  Represents a superhero with attributes for name, power, and secret identity (encapsulated as a private attribute).
- **FlyingSuperhero Class:**  
  Inherits from `Superhero` and adds a flight speed attribute. Overrides the `use_power()` method to demonstrate polymorphism.

**Example Usage:**
- Creates two superhero objects (`Shadow` and `Skybolt`).
- Demonstrates use of powers and reveals secret identities.

---

## Activity 2: Polymorphism Challenge

- **Vehicle Base Class:**  
  Defines a generic `move()` method.
- **Car, Plane, Boat Classes:**  
  Each inherits from `Vehicle` and overrides the `move()` method to print a unique action.

**Example Usage:**
- Creates a list of vehicles and calls `move()` on each, showing polymorphism in action.

---

## How to Run

1. Make sure you have Python installed.
2. Run the script in your terminal or IDE:

   ```
   python script.py
   ```

3. Observe the output demonstrating class features and polymorphism.

---

## File Structure

- `script.py` : Contains all class definitions and example usage.

---

## Concepts Demonstrated

- **Encapsulation:** Private attributes in `Superhero`.
- **Inheritance:** `FlyingSuperhero` inherits from `Superhero`; vehicle classes inherit from `Vehicle`.
- **Polymorphism:** Overridden `move()` methods in vehicle classes.

---

## Output Example

```
Shadow uses Invisibility!
Shadow's secret identity is Alex Night
Skybolt flies at 800 km/h using Lightning!
Skybolt's secret identity is Sam Storm

--- Polymorphism Challenge ---

Driving 🚗
Flying ✈️