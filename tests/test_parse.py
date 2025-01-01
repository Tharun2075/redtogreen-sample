from calc import parse_amount


def test_parse_plain():
    assert parse_amount(" 12 ") == 12


def test_parse_negative():
    assert parse_amount("-7") == -7
