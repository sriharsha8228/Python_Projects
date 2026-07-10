import pytest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from my_python_project.greeter import greet


def test_greet_with_simple_name():
    assert greet("Harsha") == "Hello, Harsha!"


def test_greet_with_multi_word_name():
    assert greet("Ada Lovelace") == "Hello, Ada Lovelace!"


def test_greet_with_unicode_name():
    assert greet("世界") == "Hello, 世界!"


def test_greet_trims_surrounding_whitespace():
    assert greet("  Sam  ") == "Hello, Sam!"


def test_greet_trims_trailing_space():
    assert greet("Ada ") == "Hello, Ada!"


def test_greet_raises_type_error_for_non_string_input():
    with pytest.raises(TypeError, match="name must be a string"):
        greet(123)


def test_greet_raises_value_error_for_empty_name():
    with pytest.raises(ValueError, match="name must not be empty"):
        greet("")


def test_greet_raises_value_error_for_whitespace_only_name():
    with pytest.raises(ValueError, match="name must not be empty"):
        greet("   ")

