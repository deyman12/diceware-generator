import sys
sys.path.insert(0, "src")
from diceware_generator.bip import WORDS
from diceware_generator.cli import generate


def test_generate():
    result = generate(6)
    parts = result["phrase"].split("-")
    assert len(parts) == 6
    assert all(p in WORDS for p in parts)
    assert result["entropy_bits"] == 66


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
