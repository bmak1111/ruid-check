"""Command-line interface: `ruid <value> [...]` or `ruid --type inn <value>`."""

from __future__ import annotations

import argparse
import sys
from typing import Optional, Sequence

from . import __version__
from .validators import detect, is_inn, is_kpp, is_ogrn, is_ogrnip, is_snils

_CHECKS = {
    "inn": is_inn,
    "ogrn": is_ogrn,
    "ogrnip": is_ogrnip,
    "kpp": is_kpp,
    "snils": is_snils,
}


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ruid",
        description="Validate Russian INN, OGRN, OGRNIP, KPP and SNILS numbers.",
    )
    parser.add_argument("values", nargs="+", help="identifiers to check")
    parser.add_argument(
        "-t", "--type", choices=sorted(_CHECKS), help="check against a specific type instead of auto-detecting"
    )
    parser.add_argument("--version", action="version", version=f"ruid-check {__version__}")
    args = parser.parse_args(argv)

    exit_code = 0
    for value in args.values:
        if args.type:
            ok = _CHECKS[args.type](value)
            kind = args.type if ok else None
        else:
            kind = detect(value)
            ok = kind is not None
        if ok:
            print(f"{value}\tOK\t{kind}")
        else:
            print(f"{value}\tINVALID")
            exit_code = 1
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
