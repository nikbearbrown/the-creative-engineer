# Test card

Write the first half before running the check. Use one card per consequential claim.

| Before running | Record |
|---|---|
| Claim and version | One bounded statement and the version under test |
| Conditions | Fixtures, environment, starting state and scope |
| Procedure and evidence | What to do, what to observe and where the record will be |
| Pass criterion | What result would meet the criterion |
| Meaningful failure | The result that would count against the claim and why |
| Known-good and known-bad controls | Why each case belongs there; how to detect a setup error |
| Method and owner | Deterministic check, provisional model review, human observation or domain judgment; name the accountable reviewer |

| After running | Record |
|---|---|
| Every attempt | Date, revision, actual observation, status and evidence link |
| Result and limits | What the evidence supports and what it cannot establish |
| Open human question | What still needs judgment, and from whom |
| Sign-off | Who accepted what, on which version, if applicable |

Use **pass**, **fail**, **not run**, or **inconclusive**. A setup error that prevented execution is not a behavior failure. If you learn that a criterion needs changing, record the reason and version, keep the original results, and check the revision against fresh cases.
