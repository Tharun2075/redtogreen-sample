import random
import time


def test_timing():
    """Fails about 40% of the time, seeded from the clock."""
    assert random.Random(time.time_ns()).random() >= 0.4
