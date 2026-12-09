# ruid-check

[![CI](https://github.com/bmak1111/ruid-check/actions/workflows/ci.yml/badge.svg)](https://github.com/bmak1111/ruid-check/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Tiny, **zero-dependency** Python library and CLI that validates Russian tax and
registration identifiers using their official checksum algorithms:

| Identifier | Digits | What it identifies | Check |
|------------|--------|--------------------|-------|
| INN        | 10 / 12 | legal entity / individual taxpayer | weighted mod-11 checksum |
| OGRN       | 13     | legal entity       | `first 12 digits mod 11` |
| OGRNIP     | 15     | individual entrepreneur | `first 14 digits mod 13` |
| SNILS      | 11     | pension insurance number | weighted sum mod 101 |
| KPP        | 9      | tax registration reason code | format only (no checksum exists) |

Handy for form validation, data cleaning, invoicing and accounting tools, or
anyone who gets tired of copy-pasting ten different regexes.

## Install

```bash
pip install git+https://github.com/bmak1111/ruid-check.git
```

## Library

```python
from ruid import is_inn, is_ogrn, is_snils, detect

is_inn("7707083893")        # True  (10-digit legal-entity INN)
is_inn("7707083894")        # False (bad checksum)
is_ogrn("1027700132195")    # True
is_snils("112-233-445 95")  # True  (separators are ignored)
detect("1027700132195")     # "ogrn"
```

All functions take a string, ignore spaces/dashes, and **never raise** on bad input.

## CLI

```console
$ ruid 7707083893 1027700132195 7707083894
7707083893      OK      inn
1027700132195   OK      ogrn
7707083894      INVALID
$ echo $?
1
$ ruid --type snils "112-233-445 95"
112-233-445 95  OK      snils
```

Exit code is `0` when every value is valid, `1` otherwise, so it composes well in shell scripts.

## Development

```bash
python -m pip install -e ".[test]"
python -m pytest
```

## Notes

* Passing the checksum means a number is *well-formed*, not that it is
  registered. Use the official registries (FNS / EGRUL) to confirm existence.
* Test fixtures use only publicly listed company numbers and synthetic values;
  no personal data is included.

## License

MIT — see [LICENSE](LICENSE).
