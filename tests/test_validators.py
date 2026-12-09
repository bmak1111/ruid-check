import pytest

from ruid import detect, is_inn, is_kpp, is_ogrn, is_ogrnip, is_snils, normalize

# Public registry numbers of large companies (not personal data).
INN_LEGAL = ["7707083893", "7736207543"]  # Sberbank, Yandex
OGRN = ["1027700132195", "1027700229193"]  # Sberbank, Yandex


@pytest.mark.parametrize("value", INN_LEGAL)
def test_valid_inn10(value):
    assert is_inn(value)


def test_invalid_inn10_bad_checksum():
    assert not is_inn("7707083894")


def test_inn12_synthetic():
    # build a valid 12-digit INN from a base using the official weights
    base = "50010203040"[:10]
    w1 = (7, 2, 4, 10, 3, 5, 9, 4, 6, 8)
    w2 = (3, 7, 2, 4, 10, 3, 5, 9, 4, 6, 8)
    d = [int(c) for c in base]
    n11 = sum(a * b for a, b in zip(d, w1)) % 11 % 10
    d.append(n11)
    n12 = sum(a * b for a, b in zip(d, w2)) % 11 % 10
    inn = base + str(n11) + str(n12)
    assert len(inn) == 12 and is_inn(inn)
    flipped = inn[:-1] + str((n12 + 1) % 10)
    assert not is_inn(flipped)


@pytest.mark.parametrize("bad", ["", "123", "abcdefghij", "77070838933", None])
def test_inn_garbage(bad):
    assert not is_inn(bad)


def test_inn_ignores_separators():
    assert is_inn("7707-083-893")
    assert is_inn(" 7707 083 893 ")


@pytest.mark.parametrize("value", OGRN)
def test_valid_ogrn(value):
    assert is_ogrn(value)


def test_invalid_ogrn():
    assert not is_ogrn("1027700132196")
    assert not is_ogrn("0027700132195")
    assert not is_ogrn("102770013219")


def test_ogrnip_synthetic():
    base = "31234567890123"
    ogrnip = base + str(int(base) % 13 % 10)
    assert is_ogrnip(ogrnip)
    assert not is_ogrnip(base + str((int(base) % 13 % 10 + 1) % 10))


def test_kpp_format():
    assert is_kpp("770701001")
    assert is_kpp("7707AB001")
    assert is_kpp(" 7707ab001 ")
    assert not is_kpp("77070100")
    assert not is_kpp("7707@1001")
    assert not is_kpp("A70701001")


def test_snils_official_example():
    # Example from the Pension Fund of Russia specification
    assert is_snils("112-233-445 95")
    assert not is_snils("112-233-445 96")
    assert not is_snils("1122334459")


def test_snils_special_ranges():
    assert is_snils("001-001-998 00")  # below checked range: always accepted
    assert is_snils("000-000-000 00")


def test_detect():
    assert detect("7707083893") == "inn"
    assert detect("1027700132195") == "ogrn"
    assert detect("112-233-445 95") == "snils"
    assert detect("770701001") == "kpp"
    assert detect("hello") is None


def test_normalize():
    assert normalize("12-34 56.") == "123456"
    assert normalize(None) == ""
