import pytest
from um import count

def test_um_none():
    assert count("brownie") == 0
    assert count("water bottle") == 0

def test_um_itself():
    assert count("um") == 1
    assert count("um, um") == 2

def test_um_in_sentences():
    assert count("um...i want, um, cake") == 2

def test_um_case_insensitivity():
    assert count("Um um UM") == 3

def test_um_not_in_words():
    assert count("yummy") == 0
    assert count("album") == 0

