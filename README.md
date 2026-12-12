# Diceware Generator

Generate passphrases from the 2048-word BIP39 list with a CSPRNG: exactly 11 bits of entropy per word, accounted in the output.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/diceware-generator.git
```

## Usage

```bash
diceware-generator --words 6
diceware-generator --words 5 --capitalize --number --count 3
```

## Notes

- Six words is 66 bits: strong for a passphrase backed by a KDF, not a substitute for a seed phrase.
- Generated locally; nothing is stored or transmitted.

## License

MIT
