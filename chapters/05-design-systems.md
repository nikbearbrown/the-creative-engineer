# Chapter 5: Agentic Design Systems: Observability and Interpretability

*Give the agent rules it can build from. Give the reviewer evidence they can check.*

The course-resource card looks finished. Its title is legible, its spacing matches the Figma component, and the explanation sits where it should. The source link is missing. Did the agent never receive the rule? Did it receive an older version? Did it restate the rule correctly and then drop the link in the code? Or did it render a link that goes nowhere?

Those failures can look identical in a screenshot. They need different fixes. If you can’t see which rules arrived, which files changed, and what the checks actually ran, you can’t tell which fix to make. If all you have is a tool log with hundreds of lines and no starting point, you may have the evidence but still have no practical way to review it.

Build three things together:

1. **A specification an agent can use.** Put component IDs, tokens, variants, constraints, and acceptance checks in sources the agent can actually retrieve.
2. **A record of what happened.** Capture the inputs and versions, tool actions and outcomes, changes, checks, and handoffs that make a run reconstructible. That is the observability side. **Provenance** connects a specific output to the source, action, and actor that produced it.
3. **A review view a human can use.** Explain what changed, which rules matter, what failed or wasn't checked, and how to get to the original evidence. That is what *interpretability* means in this chapter. It is about understanding observable system behavior, not reconstructing a model’s private reasoning.

Chapter 3 asks who made the decision and why. Chapter 4 asks whether an interaction really works in use. This chapter gives the reviewer a route from the decision to the implementation to the test, and back again.

---

## What a Design System Is For, in This Context

In standard practice, a design system is a library of reusable components that enforces visual and behavioral consistency across a product. Buttons look the same. Cards behave the same. Color tokens are shared rather than redeclared in every file.

In this course, it is all of that plus something more specific: a machine-readable specification. An agent reading your design system should be able to determine what to reuse, what may vary within bounds, and when a proposed change requires human review before proceeding. The system is not just a collection of attractive components. It is a set of decisions that have been made, documented, and made retrievable.

The distinction matters because agents don't infer important rules from appearance the way a human collaborator might. A human looking at your design might notice that source links are always adjacent to their resource cards and conclude this is intentional. An agent sees a layout. If the adjacency rule isn't written somewhere in the retrievable context, the agent has no particular reason to preserve it.

This creates a new kind of design work: making implicit decisions explicit. The rule that seemed obvious from the design — because it was consistent, because it made visual sense — needs to be stated. Not because the agent is unintelligent. Because explicitness is what separates a rule the agent can follow from a pattern the agent can accidentally break.

---

## Four Checkpoints

Tracking whether an instruction reaches an agent requires distinguishing four stages that the phrase "the agent has the rule" collapses together.

*Authored:* is the rule explicit in a designated source? This means a component description, an annotation, a variable definition, or a project rules file — not a visual pattern that expresses the rule implicitly. A consistently applied pattern is not the same as an authored rule.

*Retrieved:* does the relevant tool response actually contain the rule? Not "the rule is in the file" — "the rule appeared in the text of the tool response." These are different claims. Figma MCP exposes different tools that return different kinds of content: design context, variable definitions, screenshots, sparse metadata. A rule in a component description may not appear in a tool response that returns the frame's layout structure. Which tool ran, and what did it return?

*Interpreted:* does the agent's restatement of the rule preserve its meaning? When you ask the agent to list the rules it retrieved, does it restate "keep the source link adjacent to the recommendation" accurately — or does it paraphrase in a way that loses the specificity?

*Implemented:* does the resulting artifact satisfy the rule? This is the check most people perform first. Start wherever a problem is visible, then trace backward through the earlier checkpoints before deciding how to fix it.

<!-- → [DIAGRAM: Four-stage pipeline. Authored (rule explicit in designated source) → Retrieved (rule appears in tool response) → Interpreted (agent's restatement preserves meaning) → Implemented (artifact satisfies rule). Gap arrows between each stage labeled with the failure mode at that gap: "rule not in a designated source," "tool didn't expose the source," "paraphrase lost specificity," "implementation diverged." Caption: A failure at implementation could be a failure at any earlier stage. Identify where the discrepancy first becomes observable.] -->

---

## Make two views of the same work

The agent should not have to infer a requirement from a screenshot. Give each consequential rule a stable ID, a versioned source, a scope and disposition, an expected behavior, and a check. A Figma component or token ID tells the agent what to reuse. A rule tells it what must survive the translation. Make clear which source governs a conflict. If a required rule is missing, stale, or contradictory, the agent should stop and ask rather than silently select one.

| Rule ID | Scope and disposition | Agent-readable requirement | Evidence expected |
| --- | --- | --- | --- |
| DS-12 | Resource card; preserve | With a valid approved source, keep a working source link next to its recommendation. | Rendered card, destination check, and the rule version used. |
| DS-18 | Status message; preserve | When catalog lookup fails, render the failure variant, not the no-match variant. Preserve the query. | Timeout and zero-match fixtures with distinct expected results, plus a retry check. |
| DS-27 | Resource card; infer within bounds | Allow the title to wrap without changing reading order or hiding the source. | A narrow render with a long title and keyboard navigation checked. |
| DS-31 | Shared components; ask first | Stop before adding or replacing a shared variant outside the brief. | A recorded approval or a blocked proposal. A rule in a file does not enforce permission by itself. |

The human reviewing this run needs a different view: “Two components changed. DS-12 failed on the new card. Open the card, compare it with the rule, and test that the source opens.” Both views point to the same rule and artifact IDs. Don’t maintain a second set of facts in prose that can drift away from the run.

---

## Observability: keep the trail as the work happens

Start with a run ID. Record the objective and scope, the actor or service responsible, the starting commit, the Figma file or node and revision (or a captured export when no revision is exposed), and the exact rules and versions available. Link related events with the same run ID, and preserve the event order or parent reference so reviewers can follow parallel steps.

| Record | Minimum evidence |
| --- | --- |
| Input or retrieval | Tool and operation, timestamp, source version or snapshot, outcome, and a locator to the returned context. Record omitted or inaccessible rules as well as retrieved ones. |
| Proposed action or decision | What was proposed, relevant rule IDs, who proposed it, and whether it was allowed, denied, deferred, or left pending. Keep human rationale separate from an agent’s explanation. |
| Actual change | Artifact and version, file diff or component changes, completed or failed status, and which action produced it. A command request is not proof it ran. |
| Check | Rule ID, artifact version, fixture or steps, expected and actual outcomes, and a log or capture. Distinguish pass, fail, not run, and inconclusive. |
| Review | Reviewer, version under review, decision and scope, checked evidence, outstanding risk, and any condition for reopening. Edits invalidate the affected checks and approval until reviewed again. |

Here, “log everything” means preserve a trace for every consequential action and outcome, including failed calls, retries, denied actions, and skipped checks. It does not mean copying passwords, access tokens, private student data, or full tool payloads into a public repository. Redact at capture where possible and link to restricted evidence when necessary. Set access and retention intentionally. If an event was expected but never captured, mark it **missing evidence**; do not turn silence into a pass. Capture tool receipts and test results from the tools that produced them when possible. Label self-reported summaries as such.

These are small-project conventions, not a requirement to install a monitoring stack. A structured run log, versioned artifact links, and a review page are enough for the lab. The relationship between an artifact, the activity that produced it, and the responsible person or system is also the organizing idea of [W3C PROV](https://www.w3.org/TR/prov-overview/).

---

### Record from the tool, then verify the capture

A request event tells you what the agent attempted. A result event, denial receipt, or test runner tells you how it ended. Collect both. If your client exposes hooks, a pre-tool hook can record an attempt and post-tool success and failure hooks can capture observed outcomes. Check which events your client actually exposes. Deliberately trigger a failure and verify it appears; reconcile an attempt with no result as **outcome unknown**, not success. An agent’s recap can help organize a run but cannot fill a missing receipt.

This synthetic event is small enough to use in the lab. The evidence locator represents an access-controlled, redacted capture rather than a public copy of the raw output.

```json
{
  "run_id": "run-17",
  "event_id": "read-02",
  "timestamp_utc": "2026-12-07T02:00:00Z",
  "actor": "design-agent",
  "operation": "get_design_context",
  "scope": "resource-card specimen",
  "rule_version": "DS-12@R-4",
  "result": "returned",
  "capture_status": "partial",
  "evidence_ref": "restricted://run-17/read-02"
}
```

Corrections are new entries linked to the original; don’t overwrite an old trace to make a run look complete. A log is also not the same as a handoff. For the next agent, make a short structured handoff derived from this record: the current artifact and rules versions, what failed or wasn’t checked, the evidence IDs, and the next permitted action. At resumption, compare those versions with the current ones before continuing. If a rule changed, the handoff is historical context, not permission to proceed under the old rule.

---

## Interpretability: give the reviewer a place to start

A reviewer shouldn’t have to read every event to discover the important thing. Start with **what changed, what matters, and what needs a decision**. Sort blockers first. For each finding, show the claim, the relevant rule, the exact artifact version, the evidence, and one action the reviewer can take. Put the underlying event or diff one click away. Label inference as inference and surface gaps instead of smoothing them over.

Here is an illustrative review card for the resource assistant. No project was run to produce these example entries:

| What the reviewer sees | What they can open or do |
| --- | --- |
| **Approval blocked: DS-12.** The recommendation renders, but its approved source cannot be opened. | Open the failed fixture and the card in build B-17; compare the expected source ID with what the link opens. |
| **First observed gap: retrieval.** The authored rule is in version R-4, but the retained response in this run did not include it. | Compare the source and the captured tool response. Check whether another recorded input supplied the rule before concluding it was unavailable to the agent. |
| **Next step:** expose the rule through an accessible source, rerun the retrieval and build, and replay the same fixture. | Inspect the new event and artifact versions. Don’t close the finding just because the new assistant report says “fixed.” |
| **Not checked:** keyboard navigation through the revised card. | Perform a keyboard pass before approving the relevant interaction. |

Switch one fact and the diagnosis changes. If DS-12 was present in the response and the restatement preserved its meaning, inspect the diff and test fixture before changing Figma or blaming retrieval. A log can tell you the first place a discrepancy is visible. It does not tell you what the model was thinking or guarantee you’ve found the root cause.

Make the review practical. Let a reviewer jump from a finding to the affected component, run the check, record what they saw, and approve, return, or block that specific build. A checkbox that says “human approved” is not enough. The receipt should say **who signed off on which version, what they checked, what they accepted, and what remains outside that approval**.

---

### Make the reviewer show their work

Give the reviewer a short form to fill out, not a pre-checked “approve” box. Require a direct check of blockers, changed must-preserve rules, and consequential accessibility or content claims. Lower-risk mechanically verified items can be sampled. A checked sample does not mark unreviewed items as reviewed.

```
Version and scope I am reviewing:
Finding or rule I checked:
Evidence I opened (event, diff, fixture, or rendered state):
What I tried and what I saw:
Untested or inconclusive items, with owner and next check:
Decision: approve this version / return for revision / block
Reviewer and date:
```

### Lab: the same failure can mean three different things

In all three synthetic runs the source-link check fails on the same build. Change only what the reviewer can establish about retrieval.

| Tool evidence | What the review view should say | Next action |
| --- | --- | --- |
| DS-12 is visible in the captured response. | **Rule present in this response.** | Inspect the restatement, diff, and rendered behavior. Do not infer intent. |
| The complete, relevant captured response omits DS-12. | **Rule absent from this response.** | Check other recorded inputs before concluding the agent never got it. |
| The response is truncated or was not captured. | **Unknown: incomplete evidence.** | Retrieve the relevant smaller Figma node, retaining the receipt for the original attempt. |

[Figma documents context-output limits in some clients](https://developers.figma.com/docs/figma-mcp-server/mcp-clients-issues/). In the partial case, a later clean retrieval helps diagnose a new run; it cannot prove what arrived in the old one. After correcting the card, rerun the same fixture on the new build. Check that a receipt for the old version cannot authorize the new one. This tests the review system itself, not just the link.

---

## The Smallest Useful Component Set

For the resource assistant, the components that need to exist are: a resource card, a source link, an action button, a status message, and a question field. Add a component when repeated behavior or styling needs a shared rule — not because a drawing can be grouped, and not because the library looks more complete with more entries.

For each component, distinguish content from state. Content varies per instance: the resource title, the relevance explanation, the action label. State varies per condition: whether the source is available or unavailable, whether the action is in its default, focused, or disabled state, whether the status message is reporting a successful result, a partial result, a no-source condition, or a lookup failure.

This distinction maps to Figma's component mechanisms. Text properties carry editable strings. Boolean visibility properties expose or hide optional layers. Instance-swap properties allow approved alternatives for a nested element. Variant properties define the named states the component can be in.

What variant properties cannot do is implement runtime behavior. A button in its disabled-looking variant still needs implementation semantics — the rendered element needs to be genuinely non-activatable, not just styled gray. The variant communicates the intended appearance. The interaction specification from Chapter 4 communicates the intended behavior. The later implementation check confirms whether both were respected.

The status message component deserves specific attention. Do not use one generic "error" variant for every failure condition. The distinctions designed in Chapter 4 — no returned matches, failed lookup, partial results, resource inaccessible — are different conditions with different messages and different recovery paths. Collapsing them into a single error variant would undo the design work that made the interface honest. Each condition is its own named variant, with its own message and its own specified next action.

<!-- → [TABLE: Component inventory. Columns: Component, Content (varies per instance), State variants (defined conditions), What the variant cannot establish. Rows: Resource card (title, explanation — source available, source unavailable — whether source link is implemented as a real link), Action button (label — default, focus, disabled — whether disabled variant is genuinely non-activatable), Status message (explanation text — no matches, failed lookup, partial results, source inaccessible — which runtime condition triggered the state), Question field (placeholder, entered query — empty, populated, loading — whether query is preserved across state changes). Caption: Content and state are different design concerns and Figma's mechanisms for them differ. Variant properties define presentation; interaction specifications define behavior.] -->

---

## Naming Variables by Purpose

Semantic names communicate why a value exists, not what the value is. `#1A1A2E` is a hex code. `color/text/primary` is a design decision. The difference is that someone who didn't create the file can read the second one and understand the intent.

For this exercise, define a small set and document what each one is for. You don't need an exhaustive token architecture. You do need to explain which differences are intentional. A system where heading text and body text happen to share the same color value may be intentionally consistent or accidentally undifferentiated — the name tells you which.

A proposed starting set for the resource assistant:

`color/text/primary` — the main reading text across all components.
`color/text/supporting` — secondary explanatory text, including relevance explanations.
`color/action/primary` — the primary action treatment.
`color/focus/indicator` — the keyboard focus indicator, a design decision that exists for accessibility reasons and should be named explicitly.
`space/resource-card/content-gap` — the separation between designated content elements within the resource card.

Document the purpose of each. Then verify the name is actually bound in the Figma file — that the component referencing `color/text/primary` is using that variable, not a hardcoded value that happens to match. Two tokens can share a value while serving different purposes. Literal equality alone does not establish correct reuse.

Apply Auto Layout where content should determine sizing. Stress the specimen: long resource titles, missing optional descriptions, narrow frames. Write down what should wrap, what should grow, and what should remain aligned. A single screenshot cannot communicate all responsive behavior. An annotation that says "title wraps; explanation truncates at two lines; source link always visible" communicates the intent. A later check verifies whether it was respected.

---

## The Preserve / Infer / Ask Table

Every design system implicitly contains three categories of decision. Making them explicit is the work that converts a design file into a specification an agent can act on.

*Preserve* rules are inviolable. They encode product requirements, safety behaviors, or design decisions where deviation would break something. "Keep the source link adjacent to its recommendation" is a preserve rule. "Use the defined status variants — do not hide the no-source condition" is a preserve rule. An agent that proposes changing a preserve rule has proposed something that requires human review before it proceeds.

*Infer within bounds* rules allow variation within a specified range. "Text may wrap while preserving content order" is an infer rule. "Card height adjusts to content; minimum height is the title plus one line of explanation" is an infer rule. The agent can make these choices without asking, as long as the choice stays within the stated bound.

*Ask first* rules define the gate. "Adding a new state or replacing an existing component requires a question before implementation." "Changing an action's meaning or removing a confirmation requires a question before implementation." These are the places where the agent's judgment is most likely to diverge from the design's integrity constraints.

For each rule, name the scope (which components or interactions it applies to), the source (which file, component, annotation, or rules file is authoritative), and the acceptance check (how you would verify it in the implementation).

The difference between a visual rule and a product rule matters here. "Use one primary action on this screen" is a visual convention — it exists to reduce visual noise and guide attention. "Do not send before approval" is a behavior requirement — it exists to prevent an action with real consequences from happening without authorization. Their acceptance checks are different. The visual rule can be verified by inspecting the rendered screen. The behavior rule requires demonstrating that no send occurs before the approval condition is satisfied. Displaying a confirmation button does not demonstrate that.

<!-- → [TABLE: Preserve/Infer/Ask table with scope, source, and check. Three sections. PRESERVE: "Keep source link adjacent to recommendation" — Scope: resource card — Source: component description — Check: inspect rendered card for link position relative to explanation. "Use defined status variants; do not hide no-source condition" — Scope: status message component — Source: component description — Check: trigger each search condition; confirm distinct messages appear. INFER WITHIN BOUNDS: "Title text may wrap; card height adjusts to content" — Scope: resource card — Source: Auto Layout definition — Check: resize frame; confirm wrap without overflow or loss of source link. ASK FIRST: "Adding a new component state requires review before implementation" — Scope: all components — Source: project rules file — Check: any new variant must be preceded by a human-visible question in the implementation session transcript.] -->

---

## Reading the Instructions Back

Before asking the agent to implement anything, ask it to read the design system back to you. The read-back has two stages, and they should be separate.

In the first stage — extraction — give the agent the specimen location and ask it to list the rules present in the tool responses, with exact source locations. Do not supply the expected rule list. If you supply the list, the agent can repeat it even when retrieval omitted a rule, which makes the extraction test uninformative.

```
Read the selected specimen and component context through Figma MCP.
List the rules actually present in the returned tool responses.
For each rule, identify its source in the returned context:
  which tool, which node, which field.
Do not add rules you know from prior context.
Do not edit or implement yet.
```

In the second stage — comparison — compare the extracted rules against your authored list. Record what was retrieved, what was omitted, and whether any restatement changed meaning.

Preserve the actual tool responses. An agent's assertion that it retrieved a rule is weaker evidence than the corresponding response text. Know which tool ran and what it returned — not just whether "the MCP context" contained the rule. Figma MCP exposes different tools that return different content: design context, variable definitions, screenshots, and sparse metadata are distinct outputs. A rule in a component description may be absent from a tool response that returns frame layout. Identify the mismatch between where you authored the rule and what the tool exposed.

If a rule exists in the file but doesn't appear in the retrieved context, that is a communication problem to solve before implementation. Fix the channel — move the rule to an accessible annotation, a separately accessible rules file, or a variable description — then re-verify retrieval before asking the agent to implement.

---

## Designing a Test That Reveals Something

The worked example uses a rule the agent wouldn't reliably satisfy by following ordinary conventions — not because unusual rules matter in themselves, but because a rule an agent would follow anyway can't tell you whether the instruction mattered.

The diagnostic structure that reveals something uses three conditions:

*Baseline:* the rule appears nowhere in the available task context. Estimate how often the output satisfies it without instruction. If the baseline rate is already high, the rule isn't unusual enough to be diagnostic.

*Direct instruction:* the rule is stated explicitly in the task prompt. Check whether the agent follows it when it's clearly supplied. If the agent doesn't follow the rule when stated directly, the experiment is telling you something different than you intended.

*Retrieved instruction:* the rule appears only in the designated design-system source, not in the task prompt. This is the check on the combined retrieval-and-implementation workflow.

Keep the task, starting files, component content, and other instructions equivalent across conditions. Use fresh sessions to reduce carryover effects. Define in advance exactly what counts as satisfying the rule. Run a small, predetermined number of trials. Report all outputs, including failures.

One pair of outputs is a demonstration, not a reliable estimate of an instruction effect. Name it as a demonstration.

Note also: the read-back is itself an intervention. Asking the agent to restate a rule may increase its salience in what follows. That is appropriate when you're testing the read-back workflow. It must be disclosed when you claim to measure unaided retrieval and implementation. Keep those conditions separate.

---

## Accepting the System, Not Just the Screenshot

The review before submission distinguishes five things a screenshot cannot verify.

*Structure:* are component instances, properties, variable bindings, and code references actually present? A rendered button that looks like the design component might be a freshly created element with hardcoded values.

*Appearance:* does the rendered output match the specimen at specified conditions? Include narrow frames, long labels, and missing optional content — not just the clean, representative case.

*Behavior:* do the state changes, keyboard operation, and recovery paths work as the interaction specification requires? The design system defines the presentation. Chapter 4's state records defined the behavior. Both require checking.

*Instruction delivery:* what tool responses document the retrieved rules? Preserve the evidence with source locations — not just a statement that retrieval succeeded.

*Content integrity:* are source attributions, limitations, and contribution records preserved correctly? A portfolio project card that attributes a team achievement to one person, or that omits the limitation section, has failed a content requirement even if the visual design is accurate.

Document unresolved gaps separately from confirmed findings. For each gap, name an owner, a next check, and the checkpoint by which it must be resolved. An open gap with a bounded resolution plan is honest. An open gap carried forward silently is not.

---

## What Would Change My Mind

The premise of this chapter — that making rules explicit and verifiable improves an agent's ability to follow them — is reasonable but not established by controlled comparison in this course's specific workflow. The research support (IFEval on instruction-following, the context-position findings on presence versus effective use of information in context) addresses related questions in different settings. If a student conducted a clean three-condition experiment and found that retrieved instructions produced no reliable improvement over baseline, that would be a genuine finding worth reporting. The chapter's method produces evidence; it doesn't guarantee a particular result.

## Still Puzzling

The preserve/infer/ask framework assumes a clean hierarchy: some rules are inviolable, some allow bounded variation, some require questions. In practice, a rule that's a preserve requirement for one project may be an infer rule for another, depending on what the product actually needs. There's no principled way to assign a rule to a category without knowing the product's actual requirements — and those are stated in the brief and the interaction specification from Chapters 2 and 4, not derivable from the design system itself. The table is a teaching structure. Its real content has to come from decisions made earlier in the project.

---

## Practice

1. Inventory the repeated parts in your selected flow. For each, write one sentence explaining why it belongs in the component set rather than as a one-off frame element.
2. For one component, separate its content properties (vary per instance) from its state variants (vary per condition). Name the Figma mechanism you would use for each.
3. Define five semantic variable names for your project. For each, document the purpose — what decision it represents, not what value it holds.
4. Stress one component with a title that is three lines long and a missing optional description. Write down what should wrap, grow, remain aligned, or change arrangement.
5. Document one responsive transition in the specimen: what changes when the frame narrows below a specified width?
6. Write three preserve rules for your design. For each, name the source that makes it authoritative and the acceptance check that would verify it in the implementation.
7. Identify one proposed change from Claude that would require an "ask first" response. Write the question you would ask before authorizing it to proceed.
8. Run the two-stage read-back. First, ask the agent to extract rules with source locations, without supplying the expected list. Second, compare against your authored rules. Record what was retrieved, what was omitted, and whether any restatement changed meaning.
9. Identify one rule that exists in the file but did not appear in the retrieved context. Diagnose whether the gap is in authoring (the rule isn't in the right source), tool selection (the tool that ran doesn't expose that source), or retrieval (the tool ran but the rule was absent from the response). These are different problems with different fixes.
10. Design a test for one preserve rule that distinguishes "the agent followed the rule from the retrieved instruction" from "the agent produced output that happens to satisfy the rule by convention." Describe the baseline condition, the direct-instruction condition, and the retrieved-instruction condition.
11. Compare structural fidelity against visual fidelity for one component. Name one thing visual fidelity can establish and one thing it cannot.
12. Audit one component — from the resource assistant or your portfolio — for unsupported claims in its content. Identify any property or behavior the content implies that the component specification doesn't actually establish.
13. For one open gap in your design system, write a bounded resolution entry: what is unresolved, why it can't yet be confirmed, what check would resolve it, who owns the check, and by which submission checkpoint it must be complete.
14. Examine one status message variant. Confirm it is named for the specific condition it represents — not a generic label — and that the message text and recovery action are appropriate to that specific condition, distinct from all other status variants.
15. Write the distinction between a visual convention and a product requirement for one rule in your preserve table. Name the different acceptance check each requires.

## Submission checkpoint: From a rule to a receipt

Bring one small design-system slice, its machine-readable rules, a recorded run, and a human review page. Include one failed or missing-rule case, then make a revision and rerun the same check. If you deliberately seed the failure, label it as a test fixture. Ask a peer who didn’t build it to start at the review page, locate the original evidence, and explain what they would approve or block. If they can’t get there without you reading the logs aloud, revise the review page. Submit the sign-off or a documented decision to block, tied to a specific artifact version. A clean screenshot alone does not complete the exercise.
