"""Display whole rupee amounts with Indian digit grouping."""

import re


def money(value: float) -> str:
    rounded = round(value)
    digits = str(abs(rounded))
    if len(digits) > 3:
        leading = re.sub(r"\B(?=(\d{2})+$)", ",", digits[:-3])
        digits = f"{leading},{digits[-3:]}"
    sign = "-" if rounded < 0 else ""
    return f"{sign}₹{digits}"
