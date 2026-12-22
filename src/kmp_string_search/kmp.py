"""Knuth-Morris-Pratt substring search built from scratch: finds
every occurrence of a pattern in a text in O(n + m) time, by
precomputing a "failure function" over the pattern that lets the
search skip re-examining text characters it has already matched,
rather than restarting the comparison from scratch at every
position (which is what makes the naive approach O(n * m) in the
worst case)."""

from __future__ import annotations

__all__ = ["build_failure_function", "find_all", "find_first"]


def build_failure_function(pattern: str) -> list[int]:
    """For each position i in `pattern`, the length of the longest
    proper prefix of `pattern[:i+1]` that is also a suffix of it.
    This is exactly the information needed during search to know
    how far to "fall back" within the pattern after a mismatch,
    without re-scanning text already confirmed to match."""
    if pattern == "":
        return []

    failure = [0] * len(pattern)
    length = 0  # length of the current longest matching prefix/suffix
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            failure[i] = length
            i += 1
        elif length > 0:
            # Falling back to the next-best candidate prefix length
            # rather than resetting straight to 0 is the core
            # insight of the failure function: that candidate was
            # already established as a genuine prefix match, so no
            # text character needs to be re-examined to confirm it.
            length = failure[length - 1]
        else:
            failure[i] = 0
            i += 1

    return failure


def find_all(text: str, pattern: str) -> list[int]:
    """Returns the starting indices of every (possibly overlapping)
    occurrence of `pattern` in `text`, found in O(len(text) +
    len(pattern)) time."""
    if pattern == "":
        raise ValueError("pattern must not be empty")
    if len(pattern) > len(text):
        return []

    failure = build_failure_function(pattern)
    matches = []
    j = 0  # number of characters of pattern currently matched

    for i, char in enumerate(text):
        while j > 0 and char != pattern[j]:
            # A mismatch after j matched characters falls back to
            # however many of those matched characters are also a
            # valid prefix to continue from - this is precisely
            # what the failure function records, and it's what
            # keeps the text pointer `i` always moving forward,
            # never backtracking.
            j = failure[j - 1]
        if char == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = failure[j - 1]  # allow overlapping matches to be found

    return matches


def find_first(text: str, pattern: str) -> int:
    """Returns the index of the first occurrence of `pattern` in
    `text`, or -1 if it does not occur."""
    matches = find_all(text, pattern)
    return matches[0] if matches else -1
