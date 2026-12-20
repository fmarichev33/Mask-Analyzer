import pytest

from analyzer import count_keyspace, estimate_entropy_bits
from generator import generate_candidates
from parser import parse_mask
from benchmark import measure_rate


def test_parse_standard_tokens() -> None:
    pools = parse_mask("?u?l?d")
    assert [len(pool) for pool in pools] == [26, 26, 10]
    assert count_keyspace(pools) == 6760


def test_parse_static_and_escaped_question() -> None:
    pools = parse_mask("Mirea??d")
    assert len(pools) == 7
    assert pools[5] == "?"
    assert pools[6] == "d"


def test_measure_rate_algorithms() -> None:
    assert measure_rate("sha256", samples=200) > 0
    assert measure_rate("pbkdf2", samples=2) > 0
    assert measure_rate("scrypt", samples=2) > 0


def test_measure_rate_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        measure_rate("unknown")
    with pytest.raises(ValueError):
        measure_rate("sha256", samples=0)
        

def test_parse_escaped_question_before_token() -> None:
    pools = parse_mask("Mirea???d")
    assert len(pools) == 7
    assert pools[5] == "?"
    assert len(pools[6]) == 10
    assert count_keyspace(pools) == 10


def test_length_range_keyspace() -> None:
    pools = parse_mask("?d")
    assert count_keyspace(pools, min_length=1, max_length=3) == 1110
    assert estimate_entropy_bits(1024) == pytest.approx(10.0)


def test_generate_candidates() -> None:
    pools = parse_mask("?d")
    items = list(generate_candidates(pools, min_length=1, max_length=2))
    assert len(items) == 110
    assert items[0] == "0"
    assert items[-1] == "99"


@pytest.mark.parametrize("bad_mask", ["", "abc?", "?z"])
def test_invalid_mask(bad_mask: str) -> None:
    with pytest.raises(ValueError):
        parse_mask(bad_mask)
