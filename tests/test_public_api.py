"""Tests for the pygrit public API — regression tests for issue #13."""

from __future__ import annotations

import pygrit
from pygrit import *  # noqa: F401,F403
from pygrit.all_tests import discover as discover_from_all_tests


def test_star_import_exposes_discover():
    """`from pygrit import *` exposes `discover` (issue #13)."""
    assert "discover" in globals()
    assert discover is discover_from_all_tests


def test_pygrit_discover_accessible_directly():
    """`pygrit.discover` is accessible directly."""
    assert pygrit.discover is discover_from_all_tests


def test_all_contains_testlab_summary_and_discover():
    """`__all__` still contains the three public names."""
    assert pygrit.__all__ == ["TestLab", "Summary", "discover"]
