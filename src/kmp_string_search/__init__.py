"""Knuth-Morris-Pratt substring search with failure-function construction, built from scratch."""

from .kmp import build_failure_function, find_all, find_first

__version__ = "0.1.0"

__all__ = ["build_failure_function", "find_all", "find_first"]
