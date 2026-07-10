import pytest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from my_python_project.greeter import greet


@pytest.mark.parametrize(
    "name,expected",
    [
        ("Harsha", "Hello, Harsha!"),
        ("Ada Lovelace", "Hello, Ada Lovelace!"),
        ("世界", "Hello, 世界!"),
        ("  Sam  ", "Hello, Sam!"),
    ],
)
def test_greet_returns_expected_value(name, expected):
    assert greet(name) == expected


def test_greet_raises_type_error_for_non_string_input():
    with pytest.raises(TypeError, match="name must be a string"):
        greet(123)


def test_greet_raises_value_error_for_empty_name():
    with pytest.raises(ValueError, match="name must not be empty"):
        greet("")

    with pytest.raises(ValueError, match="name must not be empty"):
        greet("   ")

