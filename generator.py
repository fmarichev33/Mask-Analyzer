from collections.abc import Iterator
from itertools import product
from analyzer import expand_pools, resolve_length_range


def generate_candidates(
    pools: list[str],
    min_length: int | None = None,
    max_length: int | None = None,
) -> Iterator[str]:
    low, high = resolve_length_range(pools, min_length, max_length)
    for length in range(low, high + 1):
        current = expand_pools(pools, length)
        for combo in product(*current):
            yield "".join(combo)
