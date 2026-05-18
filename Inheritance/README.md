# Inheritance

Examples for different inheritance patterns and how method resolution works.

## Theory (what to know)

- **Inheritance** models an **is-a** relationship (a `Dog` *is an* `Animal`).
- **Composition** models a **has-a** relationship (a `Car` *has an* `Engine`).
- Prefer **composition** by default in production code; use inheritance when you truly need subtype polymorphism.

### Overriding and `super()`

- Overriding: child class defines a method with the same name as the parent.
- `super()` calls the next implementation in the **MRO** (Method Resolution Order).
- In multiple inheritance, cooperative `super()` lets every class in the chain contribute work (common in mixin patterns).

### MRO (Method Resolution Order)

- Python uses **C3 linearization** to decide which base class method is chosen.
- MRO matters most in **diamond inheritance** and mixin-heavy designs.

## Real-world use cases

- Framework base classes (e.g., Django/DRF views/serializers, Pydantic models via `BaseModel`).
- Mixins to add reusable behavior (logging, validation, caching) when designed carefully.
- Plugin systems where behavior is composed from multiple mixins.

## Common pitfalls

- Deep inheritance trees that are hard to reason about and refactor.
- Multiple inheritance without consistent `super()` usage (skips base initializers).
- Using inheritance when composition would be clearer (tightly coupled design).

## Interview questions to practice

- Explain diamond inheritance and how MRO resolves it.
- What does `super()` do in multiple inheritance?
- When do you choose composition over inheritance?

## Files

- `1_single_level.py` — child inherits from one parent.
- `2_multi_level.py` — parent → child → grandchild chain.
- `3_multiple.py` — child inherits from multiple parents.
- `4_hierachical.py` — multiple children inherit from one parent.
- `5_hybrid.py` — mixed pattern (combination).
- `6_super_and_mro.py` — `super()` usage and MRO demonstration.

## Run

```powershell
python .\Inheritance\6_super_and_mro.py
```
