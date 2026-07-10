from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from my_python_project.more_functions import (
    add,
    subtract,
    multiply,
    divide,
    is_even,
    is_odd,
    square,
    cube,
    power,
    absolute_value,
    max_of_two,
    min_of_two,
    clamp,
    factorial,
    fibonacci_nth,
    reverse_string,
    capitalize_words,
    is_palindrome,
    count_vowels,
    remove_duplicates,
    flatten_list,
    merge_dicts,
    invert_dict,
    keys_with_value,
    nth_element,
    sum_list,
    average,
    median,
    mode,
    round_to,
    sanitize_filename,
    to_snake_case,
    to_camel_case,
    words_count,
    unique_chars,
    substring_count,
    longest_word,
    shortest_word,
    starts_with,
    ends_with,
    split_csv_line,
    join_strings,
    normalize_whitespace,
    replace_substring,
    is_valid_email,
    parse_int,
    safe_divide,
    dict_to_pairs,
    pairs_to_dict,
    build_url,
)


def test_add():
    """Input: a=2, b=3; Output: 5; Tests basic addition."""
    assert add(2, 3) == 5


def test_subtract():
    """Input: a=7, b=4; Output: 3; Tests subtraction."""
    assert subtract(7, 4) == 3


def test_multiply():
    """Input: a=6, b=7; Output: 42; Tests multiplication."""
    assert multiply(6, 7) == 42


def test_divide():
    """Input: numerator=10, denominator=2; Output: 5; Tests division."""
    assert divide(10, 2) == 5


def test_is_even():
    """Input: n=8 and n=7; Output: True and False; Tests even detection."""
    assert is_even(8)
    assert not is_even(7)


def test_is_odd():
    """Input: n=7 and n=8; Output: True and False; Tests odd detection."""
    assert is_odd(7)
    assert not is_odd(8)


def test_square():
    """Input: n=5; Output: 25; Tests squaring."""
    assert square(5) == 25


def test_cube():
    """Input: n=3; Output: 27; Tests cubing."""
    assert cube(3) == 27


def test_power():
    """Input: base=2, exponent=5; Output: 32; Tests exponentiation."""
    assert power(2, 5) == 32


def test_absolute_value():
    """Input: n=-9; Output: 9; Tests absolute value."""
    assert absolute_value(-9) == 9


def test_max_of_two():
    """Input: a=3, b=7; Output: 7; Tests max selection."""
    assert max_of_two(3, 7) == 7


def test_min_of_two():
    """Input: a=3, b=7; Output: 3; Tests min selection."""
    assert min_of_two(3, 7) == 3


def test_clamp():
    """Input: value=10, min=0, max=5 and value=2, min=0, max=5; Output: 5 and 2; Tests clamping."""
    assert clamp(10, 0, 5) == 5
    assert clamp(2, 0, 5) == 2


def test_factorial():
    """Input: n=5; Output: 120; Tests factorial computation."""
    assert factorial(5) == 120


def test_fibonacci_nth():
    """Input: n=7; Output: 13; Tests Fibonacci sequence."""
    assert fibonacci_nth(7) == 13


def test_reverse_string():
    """Input: value='abc'; Output: 'cba'; Tests string reversal."""
    assert reverse_string("abc") == "cba"


def test_capitalize_words():
    """Input: 'hello world'; Output: 'Hello World'; Tests word capitalization."""
    assert capitalize_words("hello world") == "Hello World"


def test_is_palindrome():
    """Input: 'A man, a plan, a canal: Panama' and 'Hello'; Output: True and False; Tests palindrome detection."""
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("Hello")


def test_count_vowels():
    """Input: 'Education'; Output: 5; Tests vowel counting."""
    assert count_vowels("Education") == 5


def test_remove_duplicates():
    """Input: [1,2,1,3]; Output: [1,2,3]; Tests duplicate removal."""
    assert remove_duplicates([1, 2, 1, 3]) == [1, 2, 3]


def test_flatten_list():
    """Input: [[1,2],[3],[4,5]]; Output: [1,2,3,4,5]; Tests list flattening."""
    assert flatten_list([[1, 2], [3], [4, 5]]) == [1, 2, 3, 4, 5]


def test_merge_dicts():
    """Input: {'a':1} and {'b':2}; Output: {'a':1,'b':2}; Tests dict merge."""
    assert merge_dicts({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}


def test_invert_dict():
    """Input: {'a':1,'b':2}; Output: {1:'a',2:'b'}; Tests dict inversion."""
    assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}


def test_keys_with_value():
    """Input: {'a':1,'b':1,'c':2}, value=1; Output: ['a','b']; Tests value lookup."""
    assert keys_with_value({"a": 1, "b": 1, "c": 2}, 1) == ["a", "b"]


def test_nth_element():
    """Input: [10,20,30], index=1; Output: 20; Tests element access."""
    assert nth_element([10, 20, 30], 1) == 20


def test_sum_list():
    """Input: [1,2,3]; Output: 6; Tests list sum."""
    assert sum_list([1, 2, 3]) == 6


def test_average():
    """Input: [2,4,6]; Output: 4; Tests average calculation."""
    assert average([2, 4, 6]) == 4


def test_median():
    """Input: [1,3,2] and [1,2,3,4]; Output: 2 and 2.5; Tests median calculation."""
    assert median([1, 3, 2]) == 2
    assert median([1, 2, 3, 4]) == 2.5


def test_mode():
    """Input: [1,2,2,3,3,3]; Output: 3; Tests mode calculation."""
    assert mode([1, 2, 2, 3, 3, 3]) == 3


def test_round_to():
    """Input: 3.14159, decimals=2; Output: 3.14; Tests rounding."""
    assert round_to(3.14159, 2) == 3.14


def test_sanitize_filename():
    """Input: 'my<>file.txt'; Output: 'myfile.txt'; Tests filename sanitization."""
    assert sanitize_filename("my<>file.txt") == "myfile.txt"


def test_to_snake_case():
    """Input: 'Hello World'; Output: 'hello_world'; Tests snake_case conversion."""
    assert to_snake_case("Hello World") == "hello_world"


def test_to_camel_case():
    """Input: 'hello world'; Output: 'helloWorld'; Tests camelCase conversion."""
    assert to_camel_case("hello world") == "helloWorld"


def test_words_count():
    """Input: 'one two three'; Output: 3; Tests word counting."""
    assert words_count("one two three") == 3


def test_unique_chars():
    """Input: 'aba'; Output: {'a','b'}; Tests unique character extraction."""
    assert unique_chars("aba") == {"a", "b"}


def test_substring_count():
    """Input: 'abababa','aba'; Output: 3; Tests overlapping substring count."""
    assert substring_count("abababa", "aba") == 3
    assert substring_count("aaaa", "aa") == 3
    assert substring_count("hello", "") == 0


def test_longest_word():
    """Input: 'small middle biggest'; Output: 'biggest'; Tests longest word detection."""
    assert longest_word("small middle biggest") == "biggest"


def test_shortest_word():
    """Input: 'small middle biggest'; Output: 'small'; Tests shortest word detection."""
    assert shortest_word("small middle biggest") == "small"


def test_starts_with():
    """Input: 'hello', prefix='he'; Output: True; Tests startswith logic."""
    assert starts_with("hello", "he")


def test_ends_with():
    """Input: 'hello', suffix='lo'; Output: True; Tests endswith logic."""
    assert ends_with("hello", "lo")


def test_split_csv_line():
    """Input: 'a, b, c'; Output: ['a','b','c']; Tests CSV splitting."""
    assert split_csv_line("a, b, c") == ["a", "b", "c"]


def test_join_strings():
    """Input: ['a','b','c'], separator=','; Output: 'a,b,c'; Tests string joining."""
    assert join_strings(["a", "b", "c"], ",") == "a,b,c"


def test_normalize_whitespace():
    """Input: ' hello   world '; Output: 'hello world'; Tests whitespace normalization."""
    assert normalize_whitespace(" hello   world ") == "hello world"


def test_replace_substring():
    """Input: 'hello world', old='world', new='there'; Output: 'hello there'; Tests substring replacement."""
    assert replace_substring("hello world", "world", "there") == "hello there"


def test_is_valid_email():
    """Input: 'user@example.com'; Output: True; Input: 'user@com'; Output: False; Tests email validation."""
    assert is_valid_email("user@example.com")
    assert not is_valid_email("user@com")


def test_parse_int():
    """Input: '10'; Output: 10; Input: 'ff', base=16; Output: 255; Tests integer parsing."""
    assert parse_int("10") == 10
    assert parse_int("ff", 16) == 255


def test_safe_divide():
    """Input: 10,2; Output: 5; Input: 10,0; Output: 0; Tests safe division."""
    assert safe_divide(10, 2) == 5
    assert safe_divide(10, 0, default=0) == 0


def test_dict_to_pairs():
    """Input: {'a':1,'b':2}; Output: [('a',1),('b',2)]; Tests dict to pairs."""
    assert set(dict_to_pairs({"a": 1, "b": 2})) == {("a", 1), ("b", 2)}


def test_pairs_to_dict():
    """Input: [('a',1),('b',2)]; Output: {'a':1,'b':2}; Tests pairs to dict."""
    assert pairs_to_dict([("a", 1), ("b", 2)]) == {"a": 1, "b": 2}


def test_build_url():
    """Input: scheme=https, host=example.com, path=/api, q=test; Output: https://example.com/api?q=test; Tests URL building."""
    assert build_url("https", "example.com", "/api", q="test") == "https://example.com/api?q=test"
