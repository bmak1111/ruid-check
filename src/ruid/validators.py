"""Checksum validators for Russian identifiers.

All functions accept a string (spaces, dashes and other separators are ignored
for numeric identifiers) and return a bool. They never raise on bad input.
"""

from __future__ import annotations

import re
from typing import List, Optional

_INN10 = (2, 4, 10, 3, 5, 9, 4, 6, 8)
_INN12_FIRST = (7, 2, 4, 10, 3, 5, 9, 4, 6, 8)
_INN12_SECOND = (3, 7, 2, 4, 10, 3, 5, 9, 4, 6, 8)

_KPP_RE = re.compile(r"^[0-9]{4}[0-9A-Z]{2}[0-9]{3}$")


def normalize(value: str) -> str:
    """Strip everything except digits (spaces, dashes, dots...)."""
    return re.sub(r"\D", "", value or "")


def _digits(value: str) -> List[int]:
    return [int(c) for c in value]


def _weighted(digits: List[int], weights) -> int:
    return sum(d * w for d, w in zip(digits, weights)) % 11 % 10


def is_inn(value: str) -> bool:
    """Validate a 10-digit (legal entity) or 12-digit (individual) INN."""
    s = normalize(value)
    if len(s) not in (10, 12):
        return False
    d = _digits(s)
    if len(s) == 10:
        return _weighted(d, _INN10) == d[9]
    return _weighted(d, _INN12_FIRST) == d[10] and _weighted(d, _INN12_SECOND) == d[11]


def is_ogrn(value: str) -> bool:
    """Validate a 13-digit OGRN (legal entities)."""
    s = normalize(value)
    if len(s) != 13 or s[0] == "0":
        return False
    return int(s[:12]) % 11 % 10 == int(s[12])


def is_ogrnip(value: str) -> bool:
    """Validate a 15-digit OGRNIP (individual entrepreneurs)."""
    s = normalize(value)
    if len(s) != 15 or s[0] == "0":
        return False
    return int(s[:14]) % 13 % 10 == int(s[14])


def is_kpp(value: str) -> bool:
    """Validate the KPP *format* (9 chars, digits plus Latin capitals in 5-6).

    KPP has no checksum, so only the structure can be verified.
    """
    return bool(_KPP_RE.match((value or "").strip().upper()))


def is_snils(value: str) -> bool:
    """Validate a SNILS (11 digits, last two are the control number)."""
    s = normalize(value)
    if len(s) != 11:
        return False
    d = _digits(s)
    # Numbers up to 001-001-998 are not checked by the Pension Fund algorithm.
    if int(s[:9]) <= 1001998:
        return True
    total = sum(d[i] * (9 - i) for i in range(9))
    if total < 100:
        control = total
    elif total in (100, 101):
        control = 0
    else:
        control = total % 101
        if control in (100, 101):
            control = 0
    return control == int(s[9:])


def detect(value: str) -> Optional[str]:
    """Guess the identifier type and return its name if it is valid.

    Returns one of "inn", "ogrn", "ogrnip", "snils", "kpp" or None.
    Types are told apart by length (INN 10/12, OGRN 13, OGRNIP 15, SNILS 11,
    KPP 9), so detection is unambiguous.
    """
    s = normalize(value)
    if len(s) in (10, 12) and is_inn(s):
        return "inn"
    if len(s) == 13 and is_ogrn(s):
        return "ogrn"
    if len(s) == 15 and is_ogrnip(s):
        return "ogrnip"
    if len(s) == 11 and is_snils(s):
        return "snils"
    if is_kpp(value):
        return "kpp"
    return None
