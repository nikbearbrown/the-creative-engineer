# Chapter 9: Designing Trust and Human Intervention in Agentic AI

*Show where a claim came from. Make it easy to check. Let the reader decide whether to rely on it.*

The course-resource assistant recommends **Recursion Practice** because it says Section 2 teaches running-time analysis. The link works. The instructor’s catalog lists the reading as approved. Section 2 is real. It also says running-time analysis is outside its scope.

What failed was not the citation. The source existed; it did not say what the assistant claimed. A working link and a confident explanation can make a weak claim look stronger than it is. The design should help the student notice the mismatch, not convince them the assistant is right.

Build two things together:

1. **Checkable provenance.** Record the claim, its exact source, the relationship between them, and how the claim or judgment was produced. Use a structured format such as JSON so a program or an agent can follow and test the record.
2. **Human inspectability.** Show a short explanation of where the information came from, with a direct path to the relevant passage, data, test, or rationale. Let the person judge the evidence without reading the entire audit log.

Chapter 5 traced an agent’s implementation. Here the object we trace is the **claim a person is being asked to rely on**.

---

## 1. Build a record that can be checked

Use a stable ID for each consequential claim and for each source. Match the locator to the medium: a document section or page; a data table, row, and dataset version; a commit and test artifact; a dated observation; or a statement attributed to the person who actually made it. If the source is restricted, say what is available to this reviewer. A link that the reviewer cannot open is not inspectable for that reviewer.

Not every source is meant to prove a fact. Ask what the source can legitimately support.

| If the basis is… | Record… | Don’t silently turn it into… |
| --- | --- | --- |
| A document or dataset | Publisher or owner, version, exact passage or data slice, units and denominator where relevant. | Proof of a claim that extends beyond the passage, population, or measurement. |
| A test or direct observation | Who or what observed it, the exact build, conditions, expected result, and actual result. | A guarantee for builds, users, or environments that weren’t tested. |
| An expert’s judgment | Who made it, their role, what they reviewed, why they reached it, and any limits they stated. | A measured finding merely because the person has expertise. |
| Your own opinion or design preference | Your name or role and the rationale you can defend. | A claim about what users prefer or what everyone should do. |
| An inference or generated suggestion | The inputs, relevant transformation or method, and what would confirm or weaken it. | A quote, observation, or verified fact. |

Record what happened in the derivation. If a number was calculated, retain the inputs and formula or code revision. If a reviewer chose an interpretation, retain their stated rationale and what they relied on. If an agent produced a summary, identify the checked inputs and its role in producing the output. Its self-report is not proof of its private reasoning.

### An example you can open

The [synthetic JSON record](examples/chapter-09/provenance.json) refers to a [local source packet](examples/chapter-09/sources.md). The example below shows one claim and the source it points to, as an excerpt from the larger record. These records are classroom fixtures; they are not actual checks on a Northeastern course.

```json
{
  "claim": {
    "id": "C2",
    "kind": "fact",
    "text": "Section 2 teaches how to analyze recursion running time.",
    "evidence": [
      {
        "source_id": "S2",
        "relationship": "contradicts",
        "basis": "Section 2 explicitly excludes running-time analysis."
      }
    ]
  },
  "source": {
    "id": "S2",
    "kind": "document",
    "attribution": "Course reading (synthetic)",
    "locator": "sources.md#s2-reading-section-2",
    "version": "reading-r2"
  }
}
```

The fixture uses a compact course schema, not the full [W3C PROV model](https://www.w3.org/TR/prov-primer/). It borrows the useful distinction between the thing produced, the activity that produced or checked it, and the person or system involved. In a live record, keep the checker, method, date, source and claim versions, and check outcome together. If a source changes, keep the old reference for the old claim and reopen checks that depend on it. Don’t let the status travel to a new source version unexamined.

### Give the checker two different jobs

| Question | Check | What it does not establish |
| --- | --- | --- |
| **Does the source exist, and did we reach the right place?** | A program can parse the record, check IDs, open the locator with authorized access, and verify a version or exact quotation where available. | A successful read doesn’t prove that the passage supports the claim. |
| **Does the source say what the claim says?** | Compare the exact claim to the cited passage, fields, data, or test output. A rule can check exact matches and recompute numbers. An AI can flag a mismatch or propose a classification with an excerpt. | An AI verdict is not ground truth. Have a person check consequential or ambiguous claims, especially where interpretation matters. |

Keep **source access** separate from **claim support**. A reachable source can support, partially support, contradict, or say nothing relevant. An inaccessible or uninspected source leaves support unknown. An opinion can be correctly attributed without being proved true. Two sources repeating the same underlying report are not two independent checks.

Try one negative case: keep the citation, change the claim so it overstates the source, and check that the verifier rejects the claim anyway. Then simulate a missing source and confirm the interface says it couldn’t verify the claim, rather than calling the source false.

---

## 2. Give people a short view with a way to drill down

The first view should answer **what is being claimed, who or what it came from, and what still matters for my choice?** Don’t start with a JSON dump or a single confidence score. Make the important limit visible before the person clicks. Let the evidence open in place or take the reviewer directly to the relevant section.

> **Recursion Practice**
>
> **Approved for Problem Set 3.** [Open the catalog entry](examples/chapter-09/sources.md#s1-approved-catalog)
>
> **What it covers:** tracing calls and identifying the base case. It does **not** cover running-time analysis. [Open Section 2](examples/chapter-09/sources.md#s2-reading-section-2)
>
> **Instructor recommendation:** trace the first example by hand. [Who said this and why?](examples/chapter-09/sources.md#s3-instructor-judgment)

This card is an example rendering after the unsupported recommendation was corrected. In an implementation, “Open Section 2” should go to the actual section or an identified capture, not a generic home page. A detail view can show the claim ID, exact passage, version, method, and conflicting evidence. A reviewer who wants still more can inspect the structured record. If another source disagrees, show the conflict when it affects the decision. If the substantive judgment is your own, say so and show the rationale instead of borrowing the voice of the source.

Make the display and record share the same claim and source IDs. Otherwise the review page can silently diverge from the record it claims to summarize. When a person records their decision, ask **what did you inspect, what did it establish, and are you willing to rely on it for this purpose?** Someone can agree that a citation is accurate and still choose not to rely on it. That is a legitimate outcome, not a failure to persuade them.

### If the user may approve an action, show that separately

Evidence, approval, and execution are different states. “The source supports this claim” does not mean “the user approved sending it.” “The user approved this draft” does not mean “the action completed.”

If the student wants to send a request for a better source, show the exact message and recipient, why the assistant is proposing it, and what happens after approval. Bind authorization to the reviewed action: action ID, recipient or target, version, and exact content and consequential parameters. If the draft or destination changes, ask for a new review. The executor should enforce the approval against a trusted record, not a field the agent can declare “approved.”

In a local mock, deliberately lose the acknowledgment after recording a send. The display should say **outcome unknown** until a state check confirms what happened. Don’t offer a blind retry that could duplicate the action, or promise an undo for a message already delivered. Preserve the distinction between correcting a draft, cancelling an action that has not taken effect, and attempting to remedy a completed action.

---

## Lab: Can another person tell what to believe?

1. Pick one claim a reader might act on. Record one factual source and one judgment or preference. Make the source locators versioned and usable. Explain precisely what each source does and does not establish.
2. Seed three cases: a working link that contradicts the claim, an incomplete source that supports only part of it, and a source the reviewer cannot open. Verify that your system reports three distinct outcomes. Mark any simulation as a fixture.
3. Show the concise card to someone who did not build it. Ask them to find the relevant evidence, explain what it says, and decide whether to rely on it. Don’t tell them where to click. Record where they got stuck or inferred more than the source supports, then revise the view and try again.
4. Submit the structured record, the short human view with links, the negative checks, and the reviewer’s decision and reasoning. For an action-capable project, add one test showing that stale approval or unknown execution does not turn into a completed action.

Judge the work by what it lets the next person verify. A reader who finds the evidence and reasonably disagrees has used the design successfully.
