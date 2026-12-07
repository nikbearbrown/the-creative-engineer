"""Synthetic classroom exercise: source existence is not source relevance."""
import sys
import unittest

CATALOG = {
    "res-047": ("Trace each recursive call.", {"recursion-tracing"}),
    "res-112": ("Merge sort splits the list and sorts each half recursively.", {"sorting"}),
}
GOOD = ("res-047", "Trace each recursive call.", "recursion-tracing")
IRRELEVANT = (
    "res-112", "Merge sort splits the list and sorts each half recursively.", "recursion-tracing"
)


def weak(case):
    return "pass" if case[0] else "no-source"


def scoped(case):
    source, quote, skill = case
    if source not in CATALOG:
        return "source-not-found"
    passage, tags = CATALOG[source]
    if not quote or quote not in passage:
        return "quote-not-found"
    if skill not in tags:
        return "skill-not-supported"
    return "pass"


class Behavior(unittest.TestCase):
    def test_fixture_is_really_irrelevant_not_missing(self):
        source, quote, skill = IRRELEVANT
        passage, tags = CATALOG[source]
        self.assertIn(quote, passage)
        self.assertNotIn(skill, tags)

    def test_known_good_passes(self):
        self.assertEqual(CHECK(GOOD), "pass")

    def test_real_but_irrelevant_source_fails_for_the_right_reason(self):
        self.assertEqual(CHECK(IRRELEVANT), "skill-not-supported")


if __name__ == "__main__":
    CHECK = weak if "--weak" in sys.argv else scoped
    unittest.main(argv=[sys.argv[0]], verbosity=2)
