# mask-analyzer

Кроссплатформенный анализатор масок в стиле John the Ripper и ленивый генератор кандидатов (`--stdout`) на стандартной библиотеке Python.

## Security Context

Помогает оценить пространство ключей (keyspace), энтропию и примерное время перебора парольной маски до запуска атаки или при аудите парольных политик.

## Usage

**Linux / macOS (Bash):**
```bash
python3 main.py --mask="?a" --min-length=1 --max-length=5
python3 main.py --mask="?d?l" --stdout | wc -l
```

**Windows (PowerShell):**
```powershell
python main.py --mask="?a" --min-length=1 --max-length=5
```

## Checks

```bash
python3 -m pytest -v
bandit -r . -x ./.venv,./tests
```

Disclaimer: This tool is developed strictly for educational purposes and authorized security testing.
