# the test runner: one fresh scenario per case. Discovery is the tier's test_*.py
# modules; the functional tier's cases are its scenario_* functions, the unit tier's are
# its test_* functions. Usage: python3 src/tests/runner.py [functional unit]

import importlib
import sys
import traceback
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SRC))

# tier -> the case-name prefix that tier's test modules carry
TIERS = {
    "functional": "scenario_",
    "unit": "test_",
}


def _cases(module, prefix: str) -> list[tuple[str, object]]:
    return [(name, fn) for name, fn in sorted(vars(module).items())
            if name.startswith(prefix) and callable(fn)]


def _run(tier: str) -> tuple[int, int]:
    from tests.mock import Scenario

    directory = Path(__file__).resolve().parent / tier
    paths = sorted(directory.glob("test_*.py")) if directory.is_dir() else []
    failed = 0
    total = 0
    for path in paths:
        try:
            module = importlib.import_module(f"tests.{tier}.{path.stem}")
        except Exception:
            failed += 1
            total += 1
            print(f"FAIL {path.stem}")
            traceback.print_exc()
            continue
        for name, fn in _cases(module, TIERS[tier]):
            total += 1
            with Scenario() as m:
                try:
                    fn(m)
                except Exception:
                    failed += 1
                    print(f"FAIL {name}")
                    traceback.print_exc()
                else:
                    print(f"PASS {name}")
    return failed, total


def main() -> None:
    tiers = [t for t in sys.argv[1:] if t in TIERS] or list(TIERS)
    results = [_run(tier) for tier in tiers]
    failed = sum(f for f, _ in results)
    total = sum(t for _, t in results)
    print(f"{total - failed}/{total} passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
