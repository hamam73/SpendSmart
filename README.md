# SpendSmart - Task 5
**Student ID:** 2600520073

## 1. Project Baseline
* Created project folder structure and initialized Git.
* Documented project in `README.md`.

## 2. External Data Fields
* Identified relevant fields from Exchange Rate API in `src/external_api.py`:
  * `base_code`: The source currency (e.g., USD).
  * `target_code`: The currency to convert to (e.g., EUR).
  * `conversion_rate`: The numeric exchange rate.

## 3. Java-to-Python Refactor
* Refactored a Java class (using private final fields) into a Python `@dataclass(frozen=True)` in `src/models.py`. `frozen=True` ensures immutability.

## 4. Pythonic Coding Conventions
* **PEP 8:** Used snake_case for functions and PascalCase for classes.
* **Type Hinting:** Used type hints (e.g., `-> dict`).
* **f-strings:** Used for string formatting (e.g., `f"Rate: {rate}"`).