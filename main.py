import argparse
import os
import sys
from benchmark import SUPPORTED_ALGORITHMS, measure_rate
from analyzer import count_keyspace, estimate_entropy_bits, format_duration
from generator import generate_candidates
from parser import parse_mask


def build_parser() -> argparse.ArgumentParser:
    cli = argparse.ArgumentParser(
        description="Анализатор масок John the Ripper и генератор кандидатов"
    )
    cli.add_argument("--mask", help="Маска в формате JtR, например '?u?l?l?d?d'")
    cli.add_argument("--min-length", type=int, default=None, help="Минимальная длина")
    cli.add_argument("--max-length", type=int, default=None, help="Максимальная длина")
    cli.add_argument(
        "--rate",
        type=float,
        default=1e10,
        help="Скорость перебора, попыток/сек (по умолчанию 1e10)",
    )
    cli.add_argument(
        "--stdout",
        action="store_true",
        help="Печатать сгенерированные кандидаты в stdout",
    )
    cli.add_argument(
        "--benchmark",
        choices=SUPPORTED_ALGORITHMS,
        default=None,
        help="Измерить реальную скорость алгоритма на текущем CPU вместо --rate",
    )
    return cli


def main() -> int:
    args = build_parser().parse_args()
    raw_mask = args.mask
    if not raw_mask and not sys.stdin.isatty():
        raw_mask = sys.stdin.read().strip()
    if not raw_mask:
        print("Ошибка: передай --mask или строку через stdin", file=sys.stderr)
        return 1

    try:
        pools = parse_mask(raw_mask)
        if args.stdout:
            for candidate in generate_candidates(
                pools, args.min_length, args.max_length
            ):
                sys.stdout.write(f"{candidate}\n")
            return 0

        if args.benchmark is not None:
            rate = measure_rate(args.benchmark)
            rate_label = f"{rate:,.0f} попыток/с, замер {args.benchmark}".replace(",", " ")
        else:
            if args.rate <= 0:
                raise ValueError("Скорость перебора (--rate) должна быть > 0")
            rate = args.rate
            rate_label = f"{rate:.0e} попыток/с"

        keyspace = count_keyspace(pools, args.min_length, args.max_length)
        entropy = estimate_entropy_bits(keyspace)
        duration = format_duration(keyspace / rate)
        print(f"Маска:      {raw_mask}")
        print(f"Комбинаций: {keyspace:,}".replace(",", " "))
        print(f"Энтропия:   {entropy:.2f} бит")
        print(f"Время:      {duration} ({rate_label})")
        return 0
    except ValueError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1
    except BrokenPipeError:
        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, sys.stdout.fileno())
        return 0
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
