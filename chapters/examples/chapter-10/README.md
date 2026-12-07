# Exercise: Make the weak checker pass the wrong case

Use the [test card](test-card.md). The catalog, quotes, labels, and results in this exercise are synthetic. The example uses only the Python standard library. It makes no network requests and sends no messages.

From the repository root:

```sh
python3 chapters/examples/chapter-10/checkers.py --weak
python3 chapters/examples/chapter-10/checkers.py
```

1. **Predict.** Both recommendations cite real records. One cites a recursion-tracing exercise; the other cites a sorting sheet with an exact recursion-related quote. Predict whether a check for a nonempty field will reject the second case.
2. **Run the weak check.** Expect an assertion failure for the irrelevant case: the checker says pass, but the test expects the wrong-skill rejection. The known-good case passes. Do not call a setup error a successful demonstration.
3. **Run the scoped check.** Assert that the bad case has a real source and exact quote before checking its skill. Expect all tests to pass. Its stronger verdict establishes agreement with a catalog tag, not whether a learner found it useful.
4. **Trade cases.** Ask a partner to write another plausible wrong recommendation. Preserve the original criterion. If the new case passes, either revise the checker and retest on a fresh case or explain why the claim needs a different kind of check.
5. **Name the human check.** If a resource is correctly tagged but unhelpful to a learner, what would a subject expert review? What would an actual learner need to try before you could make a claim about usefulness?

Submit the card, evidence from all runs, and one sentence saying what a pass does not establish. A green suite with an unsupported claim is not a successful review.
