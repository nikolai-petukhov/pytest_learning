from calculator import add
from pytest_csv_params.decorator import csv_params

import pytest

def test_add():
    assert add(2, 3) == 5

@pytest.mark.parametrize("x, y, expected", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0)
])
def test_add(x, y, expected):
    assert add(x, y) == expected


@pytest.fixture
def sample_data():
    data = [1, 2, 3, 4, 5]
    return data

def test_sum(sample_data):
    assert sum(sample_data) == 15

def test_max(sample_data):
    assert max(sample_data) == 5


@pytest.fixture
def enhanced_data():
    data = [10, 20, 30, 40, 50]
    enhanced_data = [x * 2 for x in data]
    return enhanced_data

def test_sum_enhanced(enhanced_data):
    assert sum(enhanced_data) == 300


@csv_params("test_data.csv")
def test_add(x, y, expected):
    assert add(int(x), int(y)) == int(expected)