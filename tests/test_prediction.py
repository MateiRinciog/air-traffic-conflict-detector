import numpy as np
from src.prediction import predict_state

def test_predict_state():
    position = np.array([1000.0, 2000.0])
    velocity = np.array([100.0, 50.0])

    future_position, future_altitude = predict_state(
        10,
        position,
        velocity,
        10000,
        5
    )

    assert np.allclose(future_position, np.array([2000, 2500]))
    assert future_altitude == 10050