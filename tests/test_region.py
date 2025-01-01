import os


def test_region():
    """Needs FIXTURE_REGION; fails when it is unset."""
    assert os.environ.get("FIXTURE_REGION")
