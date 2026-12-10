"""Small reusable validators for console input."""


# Checks whether a string contains non-whitespace text.
def is_non_empty(value):
    return bool(value and value.strip())


# Normalizes a search type and accepts only city or state.
def normalize_search_type(value):
    value = value.strip().casefold()
    return value if value in {"city", "state"} else None


# Normalizes a sort field and accepts only city, state, or zip.
def normalize_sort_field(value):
    value = value.strip().casefold()
    return value if value in {"city", "state", "zip"} else None
