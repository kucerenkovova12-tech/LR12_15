"""Проверка формата артикула: XX-NNNNN (две заглавные латинские буквы, дефис, пять цифр).

python regex_check.py  -> код возврата 0, если все примеры распознаны правильно
"""
import re
import sys

SKU = re.compile(r"[A-Z]{2}-[0-9]{5}")

VALID = ["EL-12345", "AB-00001", "ZZ-99999", "BK-54321", "HM-10000"]
INVALID = ["el-12345", "EL12345", "EL-1234", "EL-123456", "Э-12345"]


def is_valid(sku: str) -> bool:
    # fullmatch, а не match: иначе "EL-123456" прошёл бы по первым пяти цифрам
    return SKU.fullmatch(sku) is not None


def check(samples: list[str], expected: bool) -> int:
    errors = 0
    for sku in samples:
        good = is_valid(sku) is expected
        errors += not good
        print(f"[{'ok' if good else 'ERR'}] {sku!r:14} ожидалось {'валиден' if expected else 'невалиден'}")
    return errors


if __name__ == "__main__":
    sys.exit(1 if check(VALID, True) + check(INVALID, False) else 0)
