"""Small reusable validators for console input."""


def is_non_empty(value):
    return bool(value and value.strip())


def normalize_search_type(value):
    value = value.strip().casefold()
    return value if value in {"city", "state"} else None
