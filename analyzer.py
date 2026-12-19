import math


def expand_pools(pools: list[str], target_length: int) -> list[str]:
    if target_length < 1:
        raise ValueError("Длина должна быть >= 1")
    if target_length <= len(pools):
        return pools[:target_length]
    return pools + [pools[-1]] * (target_length - len(pools))


def resolve_length_range(
    pools: list[str],
    min_length: int | None = None,
    max_length: int | None = None,
) -> tuple[int, int]:
    low = len(pools) if min_length is None else min_length
    high = len(pools) if max_length is None else max_length
    if low < 1 or high < low:
        raise ValueError(f"Некорректный диапазон длин: {low}..{high}")
    return low, high


def count_keyspace(
    pools: list[str],
    min_length: int | None = None,
    max_length: int | None = None,
) -> int:
    low, high = resolve_length_range(pools, min_length, max_length)
    total = 0
    for length in range(low, high + 1):
        current = expand_pools(pools, length)
        total += math.prod(len(charset) for charset in current)
    return total


def estimate_entropy_bits(keyspace: int) -> float:
    return math.log2(keyspace) if keyspace > 0 else 0.0


def format_duration(seconds: float) -> str:
    if seconds < 1:
        return f"{seconds * 1000:.2f} мс"
    if seconds < 60:
        return f"{seconds:.2f} сек"
    if seconds < 3600:
        return f"{seconds / 60:.2f} мин"
    if seconds < 86400:
        return f"{seconds / 3600:.2f} ч"
    if seconds < 86400 * 365:
        return f"{seconds / 86400:.2f} дн"
    return f"{seconds / (86400 * 365):.2f} лет"
