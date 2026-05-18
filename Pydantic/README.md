# Pydantic (v2)

This folder contains Pydantic v2 examples: models, fields/constraints, validation, and serialization.

## Theory (what to know)

- Pydantic models combine:
  - **Parsing**: turning untrusted input (dict/JSON) into Python types.
  - **Validation**: enforcing constraints and producing readable errors.
  - **Serialization**: turning models back into dict/JSON for APIs/storage.
- In real systems, Pydantic is most valuable at **system boundaries**:
  - request/response payloads
  - config loading
  - message queues / event schemas

### Core concepts

- **`BaseModel`**: typed model with validation + helpers.
- **Fields**: constraints (`min_length`, `ge`, `pattern`, etc.) and metadata.
- **Aliases**: map external naming (`skuId`) to internal Python naming (`sku_id`).
- **Validators**: normalize/validate fields (`@field_validator`).
- **Dumping**:
  - `model_dump()` → Python dict
  - `model_dump_json()` → JSON string
  - `by_alias=True` when you need external field names

## Real-world use cases

- FastAPI request models + response models.
- Reading `.env`/JSON/YAML config with strict types.
- Validating events (Kafka/RabbitMQ) before processing.
- Data cleaning/normalization at ingestion time.

## Common pitfalls

- Treating Pydantic as a database ORM (it’s not).
- Over-validating deeply nested structures without measuring performance.
- Confusing “default values” with “required fields”.
- Forgetting `by_alias=True` when your API contract uses external names.

## Interview questions to practice

- Parsing vs validation: what’s the difference?
- How do aliases work and why are they useful?
- How do you hide sensitive fields when serializing?
- How do you handle validation errors and report them to callers?

## Files

- `1_Basics.py` — a simple `BaseModel` and creating an object.
- `2_Fields.py` — field constraints and aliases.
- `3_serializers.py` — `model_dump()` and `model_dump_json()`.
- `4_validation_and_aliases.py` — validators + alias usage + error display.

## Run

```powershell
python .\Pydantic\4_validation_and_aliases.py
```
