"""Shared helper for drill tests.

A drill that still raises NotImplementedError is reported as skipped, not failed,
so `pytest -q` shows how much of a lesson is left.
"""
import pytest


def run(fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except NotImplementedError:
        pytest.skip(f"{fn.__name__} not solved yet")
