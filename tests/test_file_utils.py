"""Tests for file_utils module."""

import os
import tempfile

import pytest
from freeman.file_utils import (
    file_exists,
    get_file_size,
    list_files,
    read_csv,
    read_json,
    read_text,
    write_csv,
    write_json,
    write_text,
)


@pytest.fixture
def tmp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as d:
        yield d


class TestReadWriteText:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text(path, "hello world")
        assert read_text(path) == "hello world"

    def test_overwrite(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text(path, "first")
        write_text(path, "second")
        assert read_text(path) == "second"

    def test_read_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError):
            read_text("/nonexistent/path/file.txt")

    def test_write_creates_dirs(self, tmp_dir):
        path = os.path.join(tmp_dir, "sub", "dir", "test.txt")
        write_text(path, "nested")
        assert read_text(path) == "nested"

    def test_write_type_error_filepath(self):
        with pytest.raises(TypeError):
            write_text(123, "content")

    def test_write_type_error_content(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        with pytest.raises(TypeError):
            write_text(path, 123)

    def test_read_type_error(self):
        with pytest.raises(TypeError):
            read_text(123)


class TestReadWriteJson:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        data = {"name": "Alice", "age": 30, "scores": [95, 87, 92]}
        write_json(path, data)
        result = read_json(path)
        assert result == data

    def test_read_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError):
            read_json("/nonexistent/file.json")

    def test_write_type_error(self):
        with pytest.raises(TypeError):
            write_json(123, {})

    def test_read_type_error(self):
        with pytest.raises(TypeError):
            read_json(123)


class TestReadWriteCsv:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_csv(path, data)
        result = read_csv(path)
        assert result == data

    def test_write_with_fieldnames(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        data = [{"name": "Alice", "age": "30"}]
        write_csv(path, data, fieldnames=["name", "age"])
        result = read_csv(path)
        assert result == data

    def test_write_empty_raises(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        with pytest.raises(ValueError):
            write_csv(path, [])

    def test_write_type_error(self):
        with pytest.raises(TypeError):
            write_csv(123, [{"a": "1"}])

    def test_read_type_error(self):
        with pytest.raises(TypeError):
            read_csv(123)


class TestFileExists:
    def test_existing_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "exists.txt")
        with open(path, "w") as f:
            f.write("test")
        assert file_exists(path) is True

    def test_nonexistent_file(self):
        assert file_exists("/nonexistent/file.txt") is False

    def test_directory_returns_false(self, tmp_dir):
        assert file_exists(tmp_dir) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            file_exists(123)


class TestGetFileSize:
    def test_file_size(self, tmp_dir):
        path = os.path.join(tmp_dir, "sized.txt")
        content = "hello"
        with open(path, "w") as f:
            f.write(content)
        assert get_file_size(path) == len(content)

    def test_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError):
            get_file_size("/nonexistent/file.txt")

    def test_type_error(self):
        with pytest.raises(TypeError):
            get_file_size(123)


class TestListFiles:
    def test_list_all(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        result = list_files(tmp_dir)
        assert result == ["a.txt", "b.py", "c.txt"]

    def test_filter_extension(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        result = list_files(tmp_dir, extension=".txt")
        assert result == ["a.txt", "c.txt"]

    def test_empty_directory(self, tmp_dir):
        assert list_files(tmp_dir) == []

    def test_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError):
            list_files("/nonexistent/dir")

    def test_type_error(self):
        with pytest.raises(TypeError):
            list_files(123)
