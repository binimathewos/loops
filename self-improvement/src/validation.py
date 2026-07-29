def validate_name(name):
    """Validate that a value is usable as a person's name.

    Args:
        name: The value to validate. Must be a non-empty string that
            contains at least one non-whitespace character.

    Returns:
        None.

    Raises:
        ValueError: If name is not a string, or is empty/whitespace-only.
    """
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must be a non-empty string")
