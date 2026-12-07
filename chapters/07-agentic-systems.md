# Chapter 7: Designing Agentic Systems and Conducting Workflows

*An agent acts on the world. A loop lets what happened change what it does next.*

Give three systems the same request: “Find an approved reading for this assignment.” A chat model can suggest a title. A fixed workflow can look up the assignment, run a predefined search, and format the results. An agent can look at the search outcome and decide whether to try a different authorized lookup, ask for clarification, or stop. The distinction is not the product name or the quality of its prose. It’s **who chooses the next action, what the runtime lets that action touch, and what evidence comes back**.

In this chapter, an **agent** is a goal-directed system that can select and take bounded actions through tools in an environment outside its generated text. Reading an approved catalog, running a local test, or editing a prototype are all actions in that environment. A read changes what the agent knows; a write changes external state. They need different permissions and checks. Writing “I updated the file” is neither a tool action nor proof that a file changed.

A workflow can also act on the world: a scheduled script can run a lookup and write a report. In a **fixed workflow**, the designer determines which steps and branches are available and the program follows them. In an **agent-directed system**, the model selects some next actions based on what it observes, inside the limits the runtime enforces. Most useful systems combine the two. For example, an agent may choose the next lookup, while ordinary code enforces catalog scope, validates results, and stops the run at its limit.

## The agentic loop: Observe, decide, act, check

An **agentic loop** repeats a simple cycle: observe the current state, choose a next action, check that the action is authorized, use the tool, then inspect the result and update the state. What comes back can change the next decision. Repeat only while another permitted action could help. A loop does not need to take several steps when the first one settles the task.

```text
goal + current state
  → observe available evidence
  → select a next action
  → check scope, permissions, and remaining budget
  → execute through a tool
  → observe the result and check what actually happened
  → update state
  → verify and finish / take a bounded next step / ask or stop
```

**The model proposes; the controller enforces.** A tool action can be denied, time out, or return a response that proves less than you hoped. Record the proposal, the permission decision, the executed action if any, the observation, and the reason the run stopped. Run states such as **verified**, **no match within scope**, **inconclusive**, **blocked**, and **budget exhausted** mean different things. A final message with no pending tool call is not proof of task success.

The Prompt Engineering course teaches this in [Chat, assistant, and agent](https://github.com/nikbearbrown/info-7375-prompt-engineering-for-generative-ai/blob/main/lessons/03-chat-assistant-agent/docs/en.md) and [The agent loop](https://github.com/nikbearbrown/info-7375-prompt-engineering-for-generative-ai/blob/main/lessons/04-the-agent-loop/docs/en.md). Its offline exercise uses scripted choices to test the controller before introducing a model. [Agentic Loops in *Computational Skepticism for AI*](https://github.com/nikbearbrown/computational-skepticism-for-ai/blob/main/chapters/00b-agentic-loops.md) extends that idea: draw the place where evidence enters and the gate where a proposed action must stop. The runtime examples in [OpenAI’s guide to running agents](https://developers.openai.com/api/docs/guides/agents/running-agents) give an implementation-oriented reference for loop limits, tool work, and approvals.

## Common patterns: choose what the task actually needs

Pattern names answer different questions. A **decision pattern** organizes how to choose the next action. A **workflow pattern** arranges who does what. A **checking pattern** specifies what would count as progress and who can accept it. A single design can combine all three. Naming them does not give the system more permission or make its checks independent.

| Pattern | When to use it | Course-resource example and what to check |
| --- | --- | --- |
| **Prompt chaining** (workflow) | The sequence is known in advance. | Parse the question, look up the resource, format the result. Check eligibility before passing a source to the formatting step. Start here if a fixed sequence works. |
| **Routing** (workflow) | Different inputs need different paths. | Route a known resource ID to direct lookup; route a topic question to search. Send an ambiguous assignment to clarification rather than guessing. |
| **Parallel checks** (workflow) | The tasks do not depend on one another. | Check source eligibility and link availability independently against the same candidate. A working link does not prove eligibility. Define how conflicting or missing results block release. |
| **Orchestrator and workers** (workflow) | You do not know the needed subtasks until you see the input. | An orchestrator splits a multi-part question and assigns bounded catalog reads. Each worker returns evidence and omissions. Use a single agent if it can do the work clearly. |
| **Plan and execute** (decision) | Several dependent steps benefit from a visible plan. | Resolve assignment, consult the permitted sources, then compare candidates. Revisit the plan if the assignment or source scope changes. |
| **ReAct-style adaptive tool use** (decision) | The observation determines what to try next. | An empty result on one label prompts a lookup of documented aliases. A timeout instead calls for a bounded retry or an explicit unavailable result. Retain actions and observations, not supposed access to private reasoning. |
| **Evaluator and optimizer** (workflow and checking) | Feedback is concrete enough to improve the next draft. | Draft a match explanation, check it against the cited record, and allow a limited revision. Use explicit source checks and keep a separate test; asking the generator whether its own explanation is good is not independent verification. |

These workflow names follow [Anthropic’s taxonomy](https://www.anthropic.com/research/building-effective-agents); [Yao and colleagues’ ReAct paper](https://arxiv.org/abs/2210.03629) is the reference for interleaving decisions, tool actions, and observations. The patterns describe useful arrangements, not an instruction to use all of them. Choose the smallest pattern that can handle the actual uncertainty. Parallel work is not useful if one branch needs another’s result; a second model that shares the same source and assumptions is not a second source of evidence.

Two checks transfer across all of the patterns. **Change with proof:** test the actual outcome against a criterion decided in advance, on the version you are accepting. **Review and handoff:** pause before a consequential action and show the human the exact proposed action and unresolved evidence. Resuming should use the state and authority appropriate to that moment, not infer permission from an earlier draft.

### Worked trace: the same goal, different next actions

Use a synthetic catalog and allow at most two read actions for this demonstration. A candidate counts only if its ID is in the approved catalog for the assignment, its link is verified against the fixture, and the recommendation does not claim more than the record supports.

| Step | Decision and tool action | Observation | Next step or stop |
| --- | --- | --- | --- |
| 1 | Search approved catalog for “assignment 3: axis labels.” | Successful lookup, no match; the approved assignment metadata lists “data displays” as an alias. | Try the documented alias. Do not switch to an unapproved catalog. |
| 2A | Search the approved alias; run the fixed acceptance check on the returned record. | The fixture contains a matching ID and verifies the source link. | Report the specific source with its basis. Record the verification. |
| 2B | From the same first step, try the alias under a timeout fixture. | The service did not finish. No second result is established. | Stop at the budget. Report an incomplete search, not “no resource exists.” |

Branches 2A and 2B are separate illustrative runs. An implementation that returns the same success status in both has a control or evidence problem. Start with a fixed test harness that can force both outcomes, then let the model choose among allowed actions. In the trace, the controller’s fixed checks are distinct from the agent’s choice to use the alias.

---

## Separate the Participants

The first move is to draw each participant separately in FigJam — and to name what each one is, not what it does.

The person using the interface. The interface itself. The agent operating within it. The resource store the agent can query. The review gate where a human makes a consequential decision. A notification sink, if your project includes an approval step — in this lab, a mock sink, not a real inbox.

These are not the same as the boxes in a system diagram. Each participant has a distinct set of permissions, a distinct kind of state, and a distinct relationship to accountability. The person makes decisions and bears consequences. The interface depicts state and accepts input. The agent takes bounded actions within its permitted scope. The resource store holds content that the agent can read. The review gate is where the agent's output becomes human-authorized output.

For every line connecting participants, name what crosses it. Not "data" — the specific payload, in both directions.

<!-- → [TABLE: Five-row table. Columns: Relationship, Payload, Design question, What the arrow does not establish. Rows: Person → Interface (question and chosen context — what is necessary to collect? — that the agent can use context it wasn't given), Agent → lookup tool (bounded query — which materials may be searched? — that the tool's results are accurate or complete), Tool → Agent (results and source identifiers — what does an empty result mean? — that a result answers the question), Agent → Interface (recommendation or stated limitation — what must remain uncertain? — that the recommendation is correct), Person → Review gate (approval or rejection — what exact action is authorized? — that the downstream system enforces approval). Caption: A read relationship does not imply write permission. A displayed approval button does not establish that the backend enforces approval. Name both what the arrow carries and what it doesn't grant.] -->

---

## Specify States and Transitions

The state table is where the diagram becomes a specification. For every condition the system can be in, you write the current state, the event that triggers a transition, the next state, and the evidence required before the transition is valid.

For the resource assistant:

*Received → Retrieving:* the person submits a query. Evidence required: the query is non-empty, the allowed source set is defined and accessible.

*Retrieving → Source found:* the lookup returns at least one eligible result. Evidence required: a source identifier traceable to the authorized catalog.

*Retrieving → No source:* the lookup completes with zero results and all queried catalogs responded. Evidence required: a completed lookup record with the list of sources checked and a result of none from each.

*Retrieving → Partial results:* the lookup returns results from some catalogs, but at least one catalog failed to respond. This is distinct from No source: one means the checked scope returned zero results, the other means part of the intended scope was not checked. Collapsing them produces the same false claim the chapter on interaction design warned about: "No results" when in fact "Nothing was checked" is the more accurate statement for some of what was searched.

*Retrieving → Failed:* the lookup fails before returning any results. Evidence required: an error outcome, not a generated explanation of what might be there.

*Source found → Completed journey:* the person opens a source. Evidence required: the actual destination, not a predicted one.

*No source → Review required:* the person requests to escalate or contact someone. Evidence required: the exact proposed draft, not a summary of intent.

Two things the state table makes visible that the diagram doesn't. First, the distinction between No source and Partial results — they look the same to a user who receives no useful recommendation, but they require different messages and different next actions. Second, termination: the table needs a maximum action budget, chosen explicitly, and a state for what happens when it's exhausted. That number is a design parameter. It is not a platform default.

<!-- → [DIAGRAM: State transition diagram for the resource assistant. States: Received, Retrieving, Source found, No source, Partial results, Failed, Completed journey, Review required. Transitions labeled with event and evidence required. Partial results has its own branch with a distinct message and a Retry transition. Failed has its own branch with an error record, not a generated explanation. No two terminal states share the same message or the same next action. Caption: The state table enforces the same rule as the interaction design chapter: every branch that terminates needs a distinct message and a distinct next action.] -->

---

## Make Handoffs Explicit

When one component passes output to the next, the handoff should carry three things: the payload, the provenance, and the unresolved claims.

The payload is the data. The provenance is the record of where it came from — which catalog, which version, what timestamp. The unresolved claims are the things that the payload doesn't establish but that a later stage might accidentally treat as if it does.

An illustrative handoff record:

```json
{
  "source": "resource_lookup",
  "destination": "recommendation_builder",
  "payload": { "resource_id": "course-catalog-entry-047" },
  "provenance": {
    "catalog": "authorized-course-catalog",
    "version": "2026-Q3",
    "queried_at": "2026-10-14T09:23:11Z"
  },
  "acceptance_condition": "resource_id exists in the supplied catalog at the stated version",
  "unresolved_claims": [
    "relevance to this specific question has not been judged",
    "the student has not confirmed the resource matches their task"
  ]
}
```

The acceptance condition is what the next stage can check mechanically. An identifier check can confirm the resource exists in the catalog. It cannot confirm the resource answers the question. The unresolved claims field is the explicit record of what the identifier check doesn't establish.

This structure matters because a later stage that receives only the payload — without the unresolved claims — is likely to treat the handoff as more authoritative than it is. A recommendation builder that receives a resource ID may generate a recommendation that sounds confident about relevance it has no basis to claim. The unresolved claims field is how you prevent preparation from becoming judgment through the handoff.

---

## Conduct Implementation from the Board

Give Claude the FigJam architecture and the handoff contracts before asking it to write any code. The prompt structure matters.

```
Review the board and contracts before writing code.
List missing state transitions, permissions, termination rules,
and assumptions that would change behavior if left unresolved.
Then propose a local simulator with read-only fixture lookup.
No network calls or real messages.
Do not fill unresolved product decisions silently — flag them.
```

Resolve the consequential questions. Then permit the bounded implementation. After the implementation runs, ask for a trace that separates four things: the proposed action, the attempted action, the tool result, and the final state. These are different records, and conflating them is where narrated success diverges from actual state change.

Use code as a way to test the design, not as a replacement for it. When implementation exposes an ambiguous transition — the fixture returns a result the state table doesn't have a branch for, or the simulator reaches a state that wasn't named — revise the board and the handoff contract, not just the code. Implementation discrepancies are design findings.

---

## The False-Success Test

The most important test in agentic system design is the one that separates what the agent says happened from what actually happened.

Construct a fixture in which the agent's final message reports success — "I saved the recommendation to your resource list" — but the local saved-resource list remains unchanged. Now you have two records: the transcript, which says the action occurred, and the state, which says it didn't. These are different kinds of evidence, and neither one automatically overrides the other.

The transcript establishes that the agent narrated success. The state establishes whether the expected state change occurred. Keep both. Define acceptance as a concrete predicate: the expected resource identifier appears exactly once in the saved list. Then test a missing entry (the agent said it saved but didn't) and a duplicate entry (the agent saved twice when once was intended). Do not let the same success sentence serve as both the action and its proof.

The portfolio version of this failure is announcing that an evidence link was added while the published page still points nowhere. The link was narrated. The destination doesn't exist. These are different problems with different fixes, and the only way to find the second one is to check the actual destination, not the description of what was done.

This distinction — narrated state versus actual state — is the chapter's central test. An agent that describes its own actions accurately when those actions failed is not a reliable narrator. Verification requires checking the state independently of what the agent reports.

---

## Review the Boundaries

After the simulator runs, check whether the boundaries held.

Missing provenance: does the output carry the source identifiers and catalog version it needs for the handoff to be trustworthy? An identifier without provenance is a claim that can't be verified.

Invalid source identifiers: does the acceptance condition actually reject a resource ID that isn't in the catalog? Test it with a fabricated ID.

Exhausted action budget: what happens when the simulator reaches the maximum step count? Does it halt cleanly, or does it continue past the limit?

Unauthorized writes: did the simulator attempt to write to anything outside the authorized scope? Review the diff, not the agent's description of the diff.

Tool failure: what happens when the catalog lookup throws an exception? Does the system reach the Failed state as designed, or does it silently route to No source, collapsing two distinct conditions into one?

A path validator or a prompt instruction does not create an operating-system sandbox. The permissions of the actual environment need to match the task. If the simulator is running in an environment where it has write access to the notification sink, the instruction "do not send real messages" is a request, not a boundary. Know which category each constraint falls into.

---

## What Would Change My Mind

The state machine approach to agentic system design assumes that the system's behavior can be fully described by a finite set of states and transitions. For the resource assistant, this is approximately true. For a system that takes open-ended actions in a less-bounded environment — an agent that can browse the web, send messages, and modify files — the state space becomes large enough that specifying it in a table is not practical. The design discipline this chapter teaches scales down gracefully to more bounded systems; it scales up in spirit but not in form to more open-ended ones. If you're building a more open-ended agent, the relevant adaptation is to specify the classes of states and the acceptance conditions for each class, rather than enumerating every possible state.

## Still Puzzling

The handoff contract's unresolved-claims field is designed to prevent preparation from becoming judgment through the boundary between components. But the field is only useful if the next component reads it. If the recommendation builder ignores the unresolved claims and generates a confident recommendation anyway, the field's presence in the handoff doesn't protect against the problem it was designed to prevent. The honest answer is that the unresolved-claims field is a design instrument, not an enforcement mechanism — and the acceptance condition is what actually enforces the boundary. Whether the acceptance condition is expressive enough to catch all the cases the unresolved claims name is the question that can't be answered by looking at the handoff contract alone.

---

## Practice

1. Draw your architecture with each participant as a separate named box. Replace any box labeled "AI" or "System" with a description of that participant's specific permissions and responsibilities.
2. Label every arrow with its payload. Include what flows in both directions. For every arrow, name one thing it does not grant or establish.
3. Identify one relationship in your diagram where a read permission is visible but write permission is not explicitly denied. State what would need to change to deny it.
4. Add a No source state to your state table. Write the message and the next action.
5. Add a Partial results state. Write the specific condition that routes to it (not all catalogs responded), the distinct message (different from No source), and the next action (different from No source).
6. Define the termination condition for your system. Name the maximum action budget, what happens when it's exhausted, and who set the limit.
7. Write one complete handoff contract: payload, provenance, acceptance condition, and unresolved claims. Confirm the acceptance condition is mechanically checkable by the receiving component.
8. Trace one handoff across your architecture. At the receiving component, name which unresolved claims from the sender's contract could be mistakenly treated as resolved.
9. Construct the false-success fixture. Define the predicate that would confirm the action occurred. Run the test with a missing entry and a duplicate entry. Record both results.
10. Inspect the simulator's actual state after the claimed success, independently of the transcript. Record the transcript evidence and the state evidence as separate records.
11. Identify one ambiguity in your state table that the simulator's behavior exposed. Revise the board and the handoff contract, not just the code.
12. For each boundary in your task contract, identify whether it is enforced by permissions, by the sandbox, or by instruction. For anything enforced only by instruction, name what would need to change to make it structural.
13. Test the acceptance condition with a fabricated identifier. Confirm it rejects the input. Record the actual rejection behavior, not the predicted behavior.
14. Review the simulator's diff for unauthorized writes. List all files changed, not the files the agent described as changed.
15. Write a one-paragraph description of your architecture's failure modes: the conditions under which it produces a false claim, ignores an error, or exceeds its authorized scope. This is the description a new team member would need to understand where to look when something goes wrong.

## Submission checkpoint: Show where the loop stops

Draw the participants, permitted actions, feedback arrows, and stop states for one journey. Name one fixed step and one decision that adapts to an observation. Explain why that decision benefits from an agent rather than a fixed rule. Submit a successful trace and one trace that must stop without claiming success, with tool receipts or clearly labeled offline fixtures. Include the criterion that would reject a false success, its result, and the human check or approval required before relying on the outcome.
