"""ruid-check: validators for Russian tax and registration identifiers."""

from .validators import (
    detect,
    is_inn,
    is_kpp,
    is_ogrn,
    is_ogrnip,
    is_snils,
    normalize,
)

__all__ = [
    "detect",
    "is_inn",
    "is_kpp",
    "is_ogrn",
    "is_ogrnip",
    "is_snils",
    "normalize",
]
__version__ = "0.1.0"
