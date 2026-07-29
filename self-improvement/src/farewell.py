from src.validation import validate_name


def farewell(name):
    """Build a farewell message for the given name.

    Args:
        name: The name to bid farewell to. Must be a non-empty string.

    Returns:
        A farewell string of the form "Goodbye, {name}!".

    Raises:
        ValueError: If name is not a non-empty string.
    """
    validate_name(name)
    return f"Goodbye, {name}!"
