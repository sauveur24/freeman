"""Tests for converters module."""

import pytest
from freeman.converters import (
    celsius_to_fahrenheit,
    dict_to_query_string,
    fahrenheit_to_celsius,
    flatten_list,
    hex_to_rgb,
    kg_to_pounds,
    km_to_miles,
    miles_to_km,
    pounds_to_kg,
    rgb_to_hex,
)


class TestCelsiusToFahrenheit:
    def test_freezing(self):
        assert celsius_to_fahrenheit(0) == 32

    def test_boiling(self):
        assert celsius_to_fahrenheit(100) == 212

    def test_negative(self):
        assert celsius_to_fahrenheit(-40) == -40

    def test_type_error(self):
        with pytest.raises(TypeError):
            celsius_to_fahrenheit("hot")


class TestFahrenheitToCelsius:
    def test_freezing(self):
        assert fahrenheit_to_celsius(32) == 0

    def test_boiling(self):
        assert fahrenheit_to_celsius(212) == 100

    def test_negative_crossover(self):
        assert fahrenheit_to_celsius(-40) == -40

    def test_type_error(self):
        with pytest.raises(TypeError):
            fahrenheit_to_celsius("cold")


class TestKmToMiles:
    def test_one_km(self):
        assert round(km_to_miles(1), 4) == 0.6214

    def test_zero(self):
        assert km_to_miles(0) == 0

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            km_to_miles(-5)

    def test_type_error(self):
        with pytest.raises(TypeError):
            km_to_miles("far")


class TestMilesToKm:
    def test_one_mile(self):
        assert round(miles_to_km(1), 4) == 1.6093

    def test_zero(self):
        assert miles_to_km(0) == 0

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            miles_to_km(-5)

    def test_type_error(self):
        with pytest.raises(TypeError):
            miles_to_km("far")


class TestKgToPounds:
    def test_one_kg(self):
        assert round(kg_to_pounds(1), 4) == 2.2046

    def test_zero(self):
        assert kg_to_pounds(0) == 0

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            kg_to_pounds(-1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            kg_to_pounds("heavy")


class TestPoundsToKg:
    def test_one_pound(self):
        assert round(pounds_to_kg(1), 4) == 0.4536

    def test_zero(self):
        assert pounds_to_kg(0) == 0

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            pounds_to_kg(-1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            pounds_to_kg("light")


class TestHexToRgb:
    def test_black(self):
        assert hex_to_rgb("#000000") == (0, 0, 0)

    def test_white(self):
        assert hex_to_rgb("#ffffff") == (255, 255, 255)

    def test_red(self):
        assert hex_to_rgb("#ff0000") == (255, 0, 0)

    def test_without_hash(self):
        assert hex_to_rgb("00ff00") == (0, 255, 0)

    def test_invalid_length(self):
        with pytest.raises(ValueError):
            hex_to_rgb("#fff")

    def test_invalid_chars(self):
        with pytest.raises(ValueError):
            hex_to_rgb("#zzzzzz")

    def test_type_error(self):
        with pytest.raises(TypeError):
            hex_to_rgb(123)


class TestRgbToHex:
    def test_black(self):
        assert rgb_to_hex(0, 0, 0) == "#000000"

    def test_white(self):
        assert rgb_to_hex(255, 255, 255) == "#ffffff"

    def test_red(self):
        assert rgb_to_hex(255, 0, 0) == "#ff0000"

    def test_out_of_range(self):
        with pytest.raises(ValueError):
            rgb_to_hex(256, 0, 0)

    def test_negative(self):
        with pytest.raises(ValueError):
            rgb_to_hex(-1, 0, 0)

    def test_type_error(self):
        with pytest.raises(TypeError):
            rgb_to_hex("255", 0, 0)


class TestFlattenList:
    def test_flat(self):
        assert flatten_list([1, 2, 3]) == [1, 2, 3]

    def test_nested(self):
        assert flatten_list([1, [2, 3], [4, [5]]]) == [1, 2, 3, 4, 5]

    def test_empty(self):
        assert flatten_list([]) == []

    def test_deeply_nested(self):
        assert flatten_list([[[1]], [[2]], [[3]]]) == [1, 2, 3]


class TestDictToQueryString:
    def test_simple(self):
        assert dict_to_query_string({"a": 1, "b": 2}) == "a=1&b=2"

    def test_single_param(self):
        assert dict_to_query_string({"key": "value"}) == "key=value"

    def test_empty_dict(self):
        assert dict_to_query_string({}) == ""

    def test_sorted_keys(self):
        result = dict_to_query_string({"z": 1, "a": 2})
        assert result == "a=2&z=1"

    def test_type_error(self):
        with pytest.raises(TypeError):
            dict_to_query_string("not a dict")
