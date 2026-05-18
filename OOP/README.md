# OOP

Small examples for core object-oriented concepts.

## Theory (what to know)

- **Encapsulation**: keep invariants safe by controlling how state is read/modified.
- **Abstraction**: expose a simple interface; hide messy details.
- **Inheritance**: reuse/extend behavior via subtype relationships (use carefully).
- **Polymorphism**: same interface, different implementations (duck typing is common in Python).

### Properties

- `@property` lets you expose attribute-like access while still validating/transforming.
- Prefer properties over manual `get_*/set_*` methods in Pythonic code.

## Real-world use cases

- Data models with validation (often combined with Pydantic/dataclasses).
- Wrapping external services/SDKs behind a stable interface for testing and swapping implementations.
- Domain modeling where invariants matter (money, inventory, permissions).

## Common pitfalls

- Classes that do too much (violates Single Responsibility).
- Inconsistent state updates (no clear invariants).
- Overusing inheritance when composition is simpler.

## Interview questions to practice

- Explain encapsulation in Python (where “private” is convention).
- When would you use `@property`?
- How do you design a class that is easy to test?

## Files

- `1_basics.py` — a minimal class + instance.
- `2_contructors.py` — constructor (`__init__`) usage.
- `3_encapsulation.py` — public vs "private" attributes.
- `4_data_extraction.py` — reading CSV/TSV/JSON/Parquet with Pandas.
- `5_methods.py` — instance methods.
- `6_inheritance.py` — basic inheritance in OOP context.
- `7_properties.py` — properties (`@property`) for validation/derived values.

## Run

```powershell
python .\OOP\7_properties.py
```

Note: Parquet support in Pandas requires `pyarrow` (recommended) or `fastparquet`.
