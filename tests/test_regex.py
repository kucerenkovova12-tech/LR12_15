from regex_check import INVALID, VALID, is_valid


def test_all_valid_samples_match():
    rejected = [v for v in VALID if not is_valid(v)]
    assert rejected == []


def test_all_invalid_samples_rejected():
    accepted = [v for v in INVALID if is_valid(v)]
    assert accepted == []


def test_surrounding_whitespace_is_invalid():
    assert not is_valid(" EL-12345")
    assert not is_valid("EL-12345\n")
