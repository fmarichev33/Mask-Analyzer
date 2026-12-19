# Mask-Analyzer

Кроссплатформенный анализатор масок в стиле John the Ripper и ленивый генератор кандидатов (`--stdout`) на стандартной библиотеке Python.

## Security Context

Помогает оценить пространство ключей (keyspace), энтропию и примерное время перебора парольной маски до запуска атаки или при аудите парольных политик.

## Setup

Клонируйте репозиторий и перейдите в корневую папку проекта (где находится `main.py`).

**Linux / macOS (Bash):**
```bash
git clone https://github.com/fmarichev33/Mask-Analyzer.git
cd Mask-Analyzer
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/fmarichev33/Mask-Analyzer.git
cd Mask-Analyzer
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Usage

Все команды запускаются из корневой папки репозитория с активированным `.venv`:

**Linux / macOS (Bash):**
```bash
python main.py --mask="?a" --min-length=1 --max-length=5
python main.py --mask="?d?l" --stdout | wc -l
```

**Windows (PowerShell):**
```powershell
python main.py --mask="?a" --min-length=1 --max-length=5
```

## Checks

```bash
python -m pip install pytest bandit
python -m pytest -v
bandit -r . -x ./.venv,./tests
```

Disclaimer: This tool is developed strictly for educational purposes and authorized security testing.
