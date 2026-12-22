# kmp-string-search

Knuth-Morris-Pratt substring search built entirely from scratch:
finds every occurrence of a pattern in a text in O(n + m) time, by
precomputing a failure function over the pattern that lets the
search skip re-examining text characters it has already confirmed,
rather than restarting the comparison from scratch at every
position - which is what makes a naive search O(n * m) in the
worst case.

## Decisions worth knowing

- **On a mismatch, the search falls back to `failure[j - 1]` rather
  than resetting the matched-length counter straight to 0.** That
  fallback value is exactly the length of the longest prefix of the
  pattern that is also a suffix of what was already matched - a
  genuinely confirmed partial match - so falling back to it never
  requires re-examining any text character, which is the entire
  performance advantage of KMP over naive search. Demonstrated
  directly in the tests and demo on a deliberately repetitive
  "worst case for naive search" input.
- **`find_all` continues searching after a full match by falling
  back via the failure function, rather than advancing past the
  whole matched pattern**, which is what allows overlapping
  occurrences to all be found (e.g. all three overlapping
  occurrences of `"abab"` in `"abababab"`), not just the first of
  each overlapping group.
- **Correctness is verified by direct agreement with a brute-force
  reference search** across many random text/pattern pairs over a
  deliberately small two-character alphabet - small alphabets
  maximize the chance of repeated-prefix structure that could
  expose a subtle failure-function bug that a larger, more varied
  alphabet might not happen to trigger.

## Usage

```python
from kmp_string_search import find_all, find_first

find_all("abababab", "abab")     # [0, 2, 4] - overlapping matches included
find_first("hello world", "world")  # 6
```

## Tests

`pytest` (13 tests) plus an end-to-end demo: finding overlapping DNA
motif occurrences, locating the first occurrence of a search term in
a document, confirming fast performance on a 50,000-character
worst-case-for-naive-search input, and 1000 random text/pattern
pairs all matching a brute-force reference search.

- `test_finds_overlapping_occurrences` and the demo's DNA-motif
  example are the direct regression coverage for the
  failure-function fallback-after-match behavior - the detail most
  likely to be implemented incorrectly (advancing past the whole
  match, rather than falling back, would silently miss valid
  overlapping occurrences).

## Known limitations

- This implementation searches for exactly one literal pattern at a
  time; finding multiple distinct patterns simultaneously would
  need a different algorithm (such as Aho-Corasick) built for that
  purpose.
- Matching is case-sensitive and exact (no wildcards, regular
  expressions, or fuzzy/approximate matching) - this is a literal
  substring search, by design.
