import requests


def get_exchange_rate(base_currency: str, target_currency: str) -> dict:
    """
    Identified External-Data Fields:
    - base_code: The source currency.
    - conversion_rate: The rate to convert to target currency.
    """
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        return {
            "base_code": data.get("base"),
            "target_code": target_currency,
            "conversion_rate": data.get("rates", {}).get(target_currency)
        }
    except Exception as e:
        print(f"Error: {e}")
        return {}