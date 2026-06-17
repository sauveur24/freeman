"""Tests for validators module."""

import pytest
from freeman.validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    validate_schema,
)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_valid_email_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com/path") is True

    def test_invalid_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_url(123)


class TestIsValidIp:
    def test_valid_ip(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_valid_ip_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_valid_ip_max(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_invalid_too_high(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_invalid_negative(self):
        assert is_valid_ip("-1.0.0.0") is False

    def test_invalid_too_few_octets(self):
        assert is_valid_ip("192.168.1") is False

    def test_invalid_too_many_octets(self):
        assert is_valid_ip("192.168.1.1.1") is False

    def test_invalid_non_numeric(self):
        assert is_valid_ip("abc.def.ghi.jkl") is False

    def test_invalid_leading_zero(self):
        assert is_valid_ip("01.01.01.01") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_ip(192)


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("str0ng!pass") is False

    def test_no_lowercase(self):
        assert is_strong_password("STR0NG!PASS") is False

    def test_no_digit(self):
        assert is_strong_password("Strong!Pass") is False

    def test_no_special_char(self):
        assert is_strong_password("Str0ngPassw") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_strong_password(12345678)


class TestValidateSchema:
    def test_valid_data(self):
        data = {"name": "Alice", "age": 30}
        schema = {"name": str, "age": int}
        assert validate_schema(data, schema) == []

    def test_missing_field(self):
        data = {"name": "Alice"}
        schema = {"name": str, "age": int}
        errors = validate_schema(data, schema)
        assert len(errors) == 1
        assert "Missing required field: age" in errors[0]

    def test_wrong_type(self):
        data = {"name": "Alice", "age": "thirty"}
        schema = {"name": str, "age": int}
        errors = validate_schema(data, schema)
        assert len(errors) == 1
        assert "expected int" in errors[0]

    def test_multiple_errors(self):
        data = {}
        schema = {"name": str, "age": int}
        errors = validate_schema(data, schema)
        assert len(errors) == 2


class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4532015112830366") is True

    def test_valid_with_spaces(self):
        assert is_valid_credit_card("4532 0151 1283 0366") is True

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4532-0151-1283-0366") is True

    def test_invalid_number(self):
        assert is_valid_credit_card("1234567890123456") is False

    def test_too_short(self):
        assert is_valid_credit_card("123") is False

    def test_non_digit(self):
        assert is_valid_credit_card("abcdefghijklm") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_credit_card(4532015112830366)


class TestIsValidPhone:
    def test_valid_10_digit(self):
        assert is_valid_phone("2125551234") is True

    def test_valid_with_dashes(self):
        assert is_valid_phone("212-555-1234") is True

    def test_valid_with_parens(self):
        assert is_valid_phone("(212) 555-1234") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+12125551234") is True

    def test_valid_with_leading_one(self):
        assert is_valid_phone("12125551234") is True

    def test_invalid_too_short(self):
        assert is_valid_phone("12345") is False

    def test_invalid_letters(self):
        assert is_valid_phone("abc-def-ghij") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_phone(2125551234)
