from dataclasses import dataclass

# JAVA REFACTOR DEMONSTRATION:
# Java requires boilerplate (private fields, constructor, getters).
# Python uses @dataclass(frozen=True) to replace this and make it immutable.

@dataclass(frozen=True)
class Transaction:
    id: int
    amount: float