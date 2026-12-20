import hashlib
import hmac
import os
import time
from collections.abc import Callable


SUPPORTED_ALGORITHMS = ("sha256", "pbkdf2", "scrypt")

DEFAULT_SAMPLES: dict[str, int] = {
    "sha256": 50_000,
    "pbkdf2": 20,
    "scrypt": 10,
}


def build_hasher(algorithm: str, salt: bytes) -> Callable[[bytes], bytes]:
    if algorithm == "sha256":
        return lambda candidate: hashlib.sha256(salt + candidate).digest()
    if algorithm == "pbkdf2":
        return lambda candidate: hashlib.pbkdf2_hmac(
            "sha256", candidate, salt, iterations=200_000
        )
    if algorithm == "scrypt":
        return lambda candidate: hashlib.scrypt(
            candidate, salt=salt, n=16384, r=8, p=1, dklen=32
        )
    raise ValueError(f"Неизвестный алгоритм: {algorithm}")


def measure_rate(algorithm: str, samples: int | None = None) -> float:
    if algorithm not in SUPPORTED_ALGORITHMS:
        choices = ", ".join(SUPPORTED_ALGORITHMS)
        raise ValueError(f"Неизвестный алгоритм '{algorithm}'. Доступны: {choices}")

    count = DEFAULT_SAMPLES[algorithm] if samples is None else samples
    if count < 1:
        raise ValueError("Число итераций замера должно быть >= 1")

    salt = os.urandom(16)
    hasher = build_hasher(algorithm, salt)
    target = hasher(b"probe-warmup")

    start = time.perf_counter()
    for index in range(count):
        digest = hasher(f"cand-{index}".encode())
        hmac.compare_digest(digest, target)
    elapsed = time.perf_counter() - start

    return count / max(elapsed, 1e-9)
