import pytest
from app.chunking import chunk_text

def test_basic_overlap():
    assert chunk_text("abcdefghij", size=4, overlap=1) == ["abcd", "defg", "ghij"]

def test_larger_overlap():
    assert chunk_text("abcdefgh", size=4, overlap=2) == ["abcd", "cdef", "efgh"]

def test_blank_text():
    assert chunk_text("   \n") == []

def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_text("abc", size=4, overlap=4)