from pathlib import Path


class Paths:

    """Centralized configuration for project directory paths."""

    # Define base paths
    BASE_DIR = Path("data")

    # Input
    DATA_INPUT = BASE_DIR / "input"

    # Output
    DATA_OUTPUT = BASE_DIR / "output"
