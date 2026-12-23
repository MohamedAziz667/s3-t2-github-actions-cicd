import pytest

from app.calc import add_task_points


def test_add_task_points_nominal():
    assert add_task_points(2, 3) == 5


def test_add_task_points_negative_raises():
    with pytest.raises(ValueError):
        add_task_points(2, -1)
