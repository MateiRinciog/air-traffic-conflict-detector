import numpy as np
from src.conflict_detection import tcpa, cpa, detect_conflict

def test_tcpa_head_on():
    position1 = np.array([0.0, 0.0])
    position2 = np.array([10000.0, 0.0])
    velocity1 = np.array([100.0, 0.0])
    velocity2 = np.array([-100.0, 0.0])

    assert np.isclose(tcpa(position1, position2, velocity1, velocity2), 50)

def test_cpa_head_on():
    position1 = np.array([0.0, 0.0])
    position2 = np.array([10000.0, 0.0])
    velocity1 = np.array([100.0, 0.0])
    velocity2 = np.array([-100.0, 0.0])

    assert np.isclose(cpa(position1, position2, velocity1, velocity2), 0)

def test_same_velocity_tcpa_none():
    position1 = np.array([0.0, 0.0])
    position2 = np.array([5000.0, 0.0])
    velocity1 = np.array([100.0, 0.0])
    velocity2 = np.array([100.0, 0.0])

    assert tcpa(position1, position2, velocity1, velocity2) is None

def test_conflict_head_on():
    position1 = np.array([0.0, 0.0])
    position2 = np.array([10000.0, 0.0])
    velocity1 = np.array([100.0, 0.0])
    velocity2 = np.array([-100.0, 0.0])

    result = detect_conflict(
        position1,
        position2,
        velocity1,
        velocity2,
        300,
        9260,
        10000,
        0,
        10100,
        0,
        304.8
    )

    assert result == "CONFLICT"

def test_no_conflict_vertical_separation():
    position1 = np.array([0.0, 0.0])
    position2 = np.array([10000.0, 0.0])
    velocity1 = np.array([100.0, 0.0])
    velocity2 = np.array([-100.0, 0.0])

    result = detect_conflict(
        position1,
        position2,
        velocity1,
        velocity2,
        300,
        9260,
        10000,
        0,
        12000,
        0,
        304.8
    )

    assert result == "NO CONFLICT"

def test_no_conflict_moving_apart():
    position1 = np.array([0.0, 0.0])
    position2 = np.array([15000.0, 0.0])
    velocity1 = np.array([-100.0, 0.0])
    velocity2 = np.array([100.0, 0.0])

    result = detect_conflict(
        position1,
        position2,
        velocity1,
        velocity2,
        300,
        9260,
        10000,
        0,
        10100,
        0,
        304.8
    )

    assert result == "NO CONFLICT"