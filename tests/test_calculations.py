import numpy as np
from src.calculations import velocity_components, vector_module, relative_position, relative_velocity, horizontal_separation, vertical_separation, equirectangular_projection

def test_velocity_components_north():
    vx, vy = velocity_components(100, 0)

    assert np.isclose(vx, 0)
    assert np.isclose(vy, 100)

def test_velocity_components_east():
    vx, vy = velocity_components(100, 90)

    assert np.isclose(vx, 100)
    assert np.isclose(vy, 0)

def test_vector_module():
    assert np.isclose(vector_module(np.array([3, 4])), 5)

def test_relative_position():
    result = relative_position(np.array([1, 2]), np.array([4, 6]))

    assert np.allclose(result, np.array([3, 4]))

def test_relative_velocity():
    result = relative_velocity(np.array([100, 50]), np.array([150, 20]))

    assert np.allclose(result, np.array([50, -30]))

def test_horizontal_separation():
    position1 = np.array([0, 0])
    position2 = np.array([3000, 4000])

    assert np.isclose(horizontal_separation(position1, position2), 5000)

def test_vertical_separation():
    assert vertical_separation(10000, 10500) == 500

def test_equirectangular_same_position():
    result = equirectangular_projection(44.43, 44.43, 26.10, 26.10)

    assert np.allclose(result, np.array([0, 0]))