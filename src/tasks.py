"""
Contains task-specific business logic.
These functions are deliberately kept pure and stateless
to make them easy to test and reason about.
"""


def convert_currency(payload):
    """
    Converts currency using a static exchange rate.
    In real systems this would call an external FX service.

    Expected payload:
    {
        "amount": 150,
        "fromCurrency": "EUR",
        "toCurrency": "USD"
    }
    """

    # Hardcoded rates for demo purposes
    rates = {
        ("EUR", "USD"): 1.09,
        ("USD", "EUR"): 0.92
    }

    amount = payload["amount"]
    from_curr = payload["fromCurrency"]
    to_curr = payload["toCurrency"]

    rate = rates.get((from_curr, to_curr))
    if not rate:
        raise ValueError("Unsupported currency pair")

    return {
        "convertedAmount": round(amount * rate, 2)
    }


def calculate_interest(payload):
    """
    Calculates simple interest.

    Expected payload:
    {
        "principal": 1000,
        "annualRate": 0.015,
        "days": 90
    }
    """

    principal = payload["principal"]
    annual_rate = payload["annualRate"]
    days = payload["days"]

    interest = principal * annual_rate * (days / 365)
    return {"interest": round(interest, 2)}


def handle_task(task_type, payload):
    """
    Routes task execution based on task type.
    This makes the system easily extensible
    by adding new task handlers.
    """

    if task_type == "convert_currency":
        return convert_currency(payload)

    elif task_type == "calculate_interest":
        return calculate_interest(payload)

    else:
        # Explicit failure helps visibility in async systems
        raise ValueError(f"Unsupported task type: {task_type}")
