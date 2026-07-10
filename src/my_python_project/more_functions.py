from urllib.parse import urlencode


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def is_even(n):
    return n % 2 == 0


def is_odd(n):
    return n % 2 != 0


def square(n):
    return n * n


def cube(n):
    return n * n * n


def power(base, exponent):
    return base ** exponent


def absolute_value(n):
    return abs(n)


def max_of_two(a, b):
    return a if a >= b else b


def min_of_two(a, b):
    return a if a <= b else b


def clamp(value, minimum, maximum):
    return max(minimum, min(value, maximum))


def factorial(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci_nth(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def reverse_string(value):
    return value[::-1]


def capitalize_words(value):
    return " ".join(word.capitalize() for word in value.split())


def is_palindrome(value):
    normalized = "".join(ch.lower() for ch in value if ch.isalnum())
    return normalized == normalized[::-1]


def count_vowels(value):
    return sum(1 for ch in value.lower() if ch in "aeiou")


def remove_duplicates(items):
    return list(dict.fromkeys(items))


def flatten_list(nested_list):
    return [item for sublist in nested_list for item in sublist]


def merge_dicts(first, second):
    merged = first.copy()
    merged.update(second)
    return merged


def invert_dict(dictionary):
    return {value: key for key, value in dictionary.items()}


def keys_with_value(dictionary, value):
    return [key for key, item in dictionary.items() if item == value]


def nth_element(items, index):
    return items[index]


def sum_list(numbers):
    return sum(numbers)


def average(numbers):
    if not numbers:
        raise ValueError("numbers must not be empty")
    return sum(numbers) / len(numbers)


def median(numbers):
    if not numbers:
        raise ValueError("numbers must not be empty")
    sorted_numbers = sorted(numbers)
    length = len(sorted_numbers)
    middle = length // 2
    if length % 2 == 1:
        return sorted_numbers[middle]
    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2


def mode(numbers):
    if not numbers:
        raise ValueError("numbers must not be empty")
    counts = {}
    for item in numbers:
        counts[item] = counts.get(item, 0) + 1
    return max(counts, key=lambda key: (counts[key], -key))


def round_to(value, decimals):
    return round(value, decimals)


def sanitize_filename(filename):
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ._-" )
    return "".join(ch for ch in filename if ch in allowed).strip()


def to_snake_case(value):
    return "_".join(value.strip().replace("-", " ").split()).lower()


def to_camel_case(value):
    parts = value.strip().split()
    if not parts:
        return ""
    return parts[0].lower() + "".join(part.capitalize() for part in parts[1:])


def words_count(value):
    return len(value.split())


def unique_chars(value):
    return set(value)


def substring_count(value, substring):
    if not substring:
        return 0
    count = 0
    start = 0
    while True:
        start = value.find(substring, start)
        if start == -1:
            break
        count += 1
        start += 1
    return count


def longest_word(value):
    return max(value.split(), key=len)


def shortest_word(value):
    return min(value.split(), key=len)


def starts_with(value, prefix):
    return value.startswith(prefix)


def ends_with(value, suffix):
    return value.endswith(suffix)


def split_csv_line(line):
    return [part.strip() for part in line.split(",")]


def join_strings(strings, separator=" "):
    return separator.join(strings)


def normalize_whitespace(value):
    return " ".join(value.split())


def replace_substring(value, old, new):
    return value.replace(old, new)


def is_valid_email(email):
    if "@" not in email or email.count("@") != 1:
        return False
    username, domain = email.split("@")
    return bool(username) and "." in domain and not domain.startswith(".") and not domain.endswith(".")


def parse_int(value, base=10):
    return int(value, base)


def safe_divide(numerator, denominator, default=None):
    return numerator / denominator if denominator != 0 else default


def dict_to_pairs(dictionary):
    return list(dictionary.items())


def pairs_to_dict(pairs):
    return dict(pairs)


def build_url(scheme, host, path, **params):
    base = f"{scheme}://{host}{path}"
    if params:
        return f"{base}?{urlencode(params)}"
    return base
