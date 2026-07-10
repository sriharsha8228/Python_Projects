def greet(name: str) -> str:
    if not isinstance(name, str):
        raise TypeError("name must be a string")

    normalized_name = name.strip()
    if not normalized_name:
        raise ValueError("name must not be empty")

    return f"Hello, {normalized_name}!"
