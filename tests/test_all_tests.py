"""Tests do pygrit — descoberta automática de casos de teste.

Roda com pytest (dev-only):  python -m pytest tests -q
"""

from __future__ import annotations

from pygrit.all_tests import discover


def test_discovers_test_functions_in_test_modules(tmp_path):
    (tmp_path / "test_foo.py").write_text(
        "def test_bar() -> None:\n    assert True\n", encoding="utf-8"
    )

    cases = discover(root=tmp_path)

    assert len(cases) == 1
    assert cases[0].__name__ == "test_bar"


def test_ignores_non_test_modules(tmp_path):
    (tmp_path / "helper.py").write_text(
        "def not_a_test() -> None:\n    pass\n", encoding="utf-8"
    )

    cases = discover(root=tmp_path)

    assert len(cases) == 0
