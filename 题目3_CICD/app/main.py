def hello(name: str = "World") -> str:
    """Return a greeting message."""
    if not name or not name.strip():
        name = "World"
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(hello())
