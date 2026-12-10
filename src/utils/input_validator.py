"""Small reusable validators for console input."""


# Checks whether a string contains non-whitespace text.
def is_non_empty(value):
    return bool(value and value.strip())


# Normalizes a search type and accepts only city or state.
def normalize_search_type(value):
    value = value.strip().casefold()
    return value if value in {"city", "state"} else None
