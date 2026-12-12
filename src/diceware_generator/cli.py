"""Diceware Generator CLI."""
import argparse
import secrets
import sys

from diceware_generator.bip import WORDS


def generate(words: int = 6, separator: str = "-",
             capitalize: bool = False,
             add_number: bool = False) -> dict:
    if not 3 <= words <= 12:
        raise ValueError("words must be 3..12")
    chosen = [secrets.choice(WORDS) for _ in range(words)]
    bits = words * 11
    if capitalize:
        chosen = [w.capitalize() for w in chosen]
    phrase = separator.join(chosen)
    if add_number:
        phrase += separator + str(secrets.randbelow(100))
        bits += 6.6
    return {"phrase": phrase, "entropy_bits": round(bits, 1),
            "words": words}


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="diceware-generator")
    parser.add_argument("--words", type=int, default=6)
    parser.add_argument("--separator", default="-")
    parser.add_argument("--capitalize",
                        action="store_true")
    parser.add_argument("--number", action="store_true")
    parser.add_argument("--count", type=int, default=1)
    args = parser.parse_args(argv)
    try:
        for _ in range(args.count):
            result = generate(args.words, args.separator,
                              args.capitalize, args.number)
            print(result["phrase"])
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    bits = args.words * 11 + (6.6 if args.number else 0)
    print(f"entropy: {bits:.1f} bits "
          f"({args.words} words x 11 bits from a "
          "2048-word list)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
