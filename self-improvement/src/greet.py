from src.validation import validate_name


def greet(name):
    """Build a greeting message for the given name.

    Args:
        name: The name to greet. Must be a non-empty string.

    Returns:
        A greeting string of the form "Hello, {name}!".

    Raises:
        ValueError: If name is not a non-empty string.
    """
    validate_name(name)
    return f"Hello, {name}!"
