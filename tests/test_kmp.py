import random

import pytest

from kmp_string_search import build_failure_function, find_all, find_first


class TestBuildFailureFunction:
    def test_a_known_example_matches_the_textbook_result(self):
        assert build_failure_function("ababaca") == [0, 0, 1, 2, 3, 0, 1]

    def test_a_single_character_pattern_has_failure_zero(self):
        assert build_failure_function("a") == [0]

    def test_an_empty_pattern_has_an_empty_failure_function(self):
        assert build_failure_function("") == []

    def test_a_pattern_with_no_repeated_prefix_structure_is_all_zeros(self):
        assert build_failure_function("abcd") == [0, 0, 0, 0]


class TestFindAll:
    def test_an_empty_pattern_raises(self):
        with pytest.raises(ValueError):
            find_all("text", "")

    def test_a_pattern_longer_than_the_text_finds_nothing(self):
        assert find_all("abc", "abcd") == []

    def test_finds_a_single_occurrence(self):
        assert find_all("hello world", "world") == [6]

    def test_finds_multiple_non_overlapping_occurrences(self):
        assert find_all("abc abc abc", "abc") == [0, 4, 8]

    def test_finds_overlapping_occurrences(self):
        """The defining behavior that distinguishes this from a
        naive non-overlapping search: KMP's failure-function
        fallback (rather than resetting to zero after a full match)
        must correctly find every overlapping occurrence, not just
        the first of each overlapping group."""
        assert find_all("abababab", "abab") == [0, 2, 4]

    def test_an_absent_pattern_finds_nothing(self):
        assert find_all("hello world", "xyz") == []


class TestFindFirst:
    def test_returns_the_index_of_the_first_match(self):
        assert find_first("hello world", "world") == 6

    def test_returns_minus_one_when_absent(self):
        assert find_first("hello world", "xyz") == -1


class TestRandomStressAgainstBruteForce:
    def test_many_random_text_pattern_pairs_match_a_brute_force_search(self):
        """The core correctness property for any substring-search
        algorithm: across many random text/pattern pairs over a
        small alphabet (which maximizes the chance of overlapping
        and repeated-prefix structure that could expose a failure-
        function bug), the result must always exactly match a
        simple, obviously-correct brute-force scan."""
        rng = random.Random(1)
        alphabet = "ab"
        for _ in range(500):
            text = "".join(rng.choices(alphabet, k=rng.randint(0, 40)))
            pattern = "".join(rng.choices(alphabet, k=rng.randint(1, 6)))

            expected = [
                i for i in range(len(text) - len(pattern) + 1)
                if text[i : i + len(pattern)] == pattern
            ]
            assert find_all(text, pattern) == expected
