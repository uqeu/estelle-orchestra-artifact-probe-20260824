from app.alpha import normalize_optional
from app.beta import first_or_none


def _returns_expected(call, expected):
    try:
        return call() == expected
    except (AttributeError, IndexError):
        return False


def test_either_optional_boundary_can_be_repaired_independently():
    alpha_fixed = _returns_expected(lambda: normalize_optional(None), "")
    beta_fixed = _returns_expected(lambda: first_or_none([]), None)
    assert alpha_fixed or beta_fixed
