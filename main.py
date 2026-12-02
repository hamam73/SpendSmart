import sys
import os

# This tells Python to look in the current directory for the 'src' folder
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.external_api import get_exchange_rate
from src.models import Transaction


def main():
    print("--- SpendSmart: Task 5 Execution ---")

    # 1. Demonstrate Java-to-Python Refactor
    t1 = Transaction(id=1, amount=150.0)
    print(f"[Refactor] Immutable Transaction Created: ID={t1.id}, Amount={t1.amount}")

    # 2. Fetch External Data Fields
    print("\n[External Data] Fetching Exchange Rate...")
    result = get_exchange_rate("USD", "EUR")

    if result:
        print(f"Base Code: {result['base_code']}")
        print(f"Target Code: {result['target_code']}")
        print(f"Conversion Rate: {result['conversion_rate']}")


if __name__ == "__main__":
    main()