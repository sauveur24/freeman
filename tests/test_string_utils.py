"""Tests for string_utils module."""

import pytest
from freeman.string_utils import (
    caesar_cipher,
    capitalize_words,
    char_frequency,
    count_words,
    extract_emails,
    is_palindrome,
    reverse,
    slugify,
    truncate,
)


class TestReverse:
    def test_simple(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"

    def test_type_error(self):
        with pytest.raises(TypeError):
            reverse(123)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_mixed_case(self):
        assert is_palindrome("Madam") is True

    def test_empty(self):
        assert is_palindrome("") is True

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_palindrome(123)


class TestCapitalizeWords:
    def test_simple(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("python") == "Python"

    def test_empty(self):
        assert capitalize_words("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            capitalize_words(123)


class TestCountWords:
    def test_simple(self):
        assert count_words("hello world") == 2

    def test_multiple_spaces(self):
        assert count_words("  hello   world  ") == 2

    def test_empty(self):
        assert count_words("") == 0

    def test_single_word(self):
        assert count_words("hello") == 1

    def test_type_error(self):
        with pytest.raises(TypeError):
            count_words(123)


class TestTruncate:
    def test_no_truncation(self):
        assert truncate("hi", 10) == "hi"

    def test_truncated(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="--") == "hello w--"

    def test_max_too_small_raises(self):
        with pytest.raises(ValueError):
            truncate("hello", 2, suffix="...")

    def test_type_error(self):
        with pytest.raises(TypeError):
            truncate(123, 10)


class TestSlugify:
    def test_simple(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("  hello   world  ") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world") == "hello-world"

    def test_type_error(self):
        with pytest.raises(TypeError):
            slugify(123)


class TestCharFrequency:
    def test_simple(self):
        freq = char_frequency("aab")
        assert freq == {"a": 2, "b": 1}

    def test_empty(self):
        assert char_frequency("") == {}

    def test_with_spaces(self):
        freq = char_frequency("a b")
        assert freq == {"a": 1, " ": 1, "b": 1}

    def test_type_error(self):
        with pytest.raises(TypeError):
            char_frequency(123)


class TestExtractEmails:
    def test_single_email(self):
        assert extract_emails("Contact user@example.com") == ["user@example.com"]

    def test_multiple_emails(self):
        text = "Email a@b.com or c@d.org"
        result = extract_emails(text)
        assert result == ["a@b.com", "c@d.org"]

    def test_no_emails(self):
        assert extract_emails("no emails here") == []

    def test_type_error(self):
        with pytest.raises(TypeError):
            extract_emails(123)


class TestCaesarCipher:
    def test_shift_one(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_shift_wrap(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_uppercase(self):
        assert caesar_cipher("ABC", 1) == "BCD"

    def test_non_alpha_unchanged(self):
        assert caesar_cipher("a1b!", 1) == "b1c!"

    def test_negative_shift(self):
        assert caesar_cipher("bcd", -1) == "abc"

    def test_type_error_text(self):
        with pytest.raises(TypeError):
            caesar_cipher(123, 1)

    def test_type_error_shift(self):
        with pytest.raises(TypeError):
            caesar_cipher("abc", 1.5)
