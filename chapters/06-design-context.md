# Chapter 6: Context Engineering for Agentic Design

*Give the agent enough verified context to do the work, and a map for finding the rest.*

Ask an agent to fix labels on a course infographic. You could give it the entire design library, every workshop note, six previous drafts, and a long thread about chart styles. It might still miss the one rule that matters: a percentage needs a denominator. You could give it only “fix the labels,” and it might invent the denominator because it never saw the source table.

A better starting point is a short `AGENTS.md`: tell the agent what must always be true and where to look when the task changes. For this task it opens `docs/infographics.md`, the relevant table, and the exact Figma node. It leaves the rest of the library alone. If the source table cannot establish the denominator, it makes the gap visible rather than filling it.

This is **context engineering**: deciding what information the agent receives, what it can look up, when it should retrieve it, and what survives between stages. Prompt writing is one part. Project instructions, tools and their outputs, source files, examples, session state, and handoffs all affect what the agent can do. [Anthropic describes just-in-time retrieval alongside preloaded context](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). [Liu and colleagues’ *Lost in the Middle* experiments](https://aclanthology.org/2024.tacl-1.9/) found that some models used relevant information less reliably in the middle of long inputs on the tasks they tested. That is a reason to measure whether the important rule reached the result, not a universal token limit or a rule that short prompts always win.

## What belongs in context, and when?

| Kind of context | Load when | What to retain |
| --- | --- | --- |
| Standing instructions | At startup or the applicable project scope | The constraints that cut across tasks: what may change, where authoritative rules live, when to stop, and how to verify. Actual permissions are configured separately. |
| Task brief and acceptance checks | At the start of this task | The intended user, goal, allowable changes, required states, and definition of done. Keep high-stakes constraints visible. |
| Domain rules and skills | When the skill or subject is relevant | Infographic, accessibility, or design-system rules with scope and owner. Route to one authoritative copy instead of pasting it into multiple files. |
| Design artifacts, examples, and code | When planning or implementing the affected slice | The selected Figma node, states, variable bindings, component contracts, relevant files, and one useful example. Distinguish examples from requirements. |
| Current facts and tool results | When a claim depends on something current, absent locally, or contested | A scoped retrieval, its exact source and version or date, and enough original evidence to verify what it establishes. |
| History and handoff | When resuming or switching phases | Current version, decisions with reasons and evidence IDs, unresolved checks, and next authorized action. Keep the full trace accessible; don’t reload it by default. |

These are choices about what to load, not new authority levels. A web page, Figma description, code comment, or prior generated summary is not permission to take a new action. The design source can say how a component looks; the project owner still decides scope and sign-off.

## A small front door and a useful index

Here is an illustrative project instruction file. In a real repository, make sure the linked paths exist and describe the cases that should trigger each read.

```markdown
# Project instructions

- Use approved sources; do not invent data or source links.
- Edit only the files named in the task. Stop if a required rule or evidence is missing.
- Report what changed, which checks actually ran, and what remains unverified.

Read only the guides relevant to the task:
- Charts, rates, labels, or explanatory graphics: docs/infographics.md
- Layout, components, tokens, or interaction states: docs/design.md
- Evidence needed for review: docs/verification.md
```

A pointer has to say **when to follow it**. A bare index of thirty filenames makes the agent guess. A guide should say what it governs, link to its authoritative sources, and name the check that enforces the rule. If a frequently used rule must apply before retrieval, put that rule in the short front door. If a guide has become a second encyclopedia, split it by task or give it a section index. [OpenAI documents project instructions through AGENTS.md](https://developers.openai.com/codex/guides/agents-md); [Claude Code documents CLAUDE.md and its loading behavior](https://code.claude.com/docs/en/memory). Confirm what your client loaded rather than assuming the same filename or lookup behavior across clients. A pointer to read a file on demand is different from an import that includes it automatically.

### Verified first, current when necessary

1. **Use the approved source matched to the claim.** A project rule governs the prototype. A dataset and its definitions govern its numbers. An official product reference governs a claim about tool behavior for its applicable version. Neither a search snippet nor a confident model answer can replace those.
2. **Look outward for a reason.** Search when the project lacks an answer, behavior may have changed, or two sources disagree. Scope the question, prefer a primary source, open it, record the relevant passage and date or revision, and distinguish what it says from your inference. Search results are evidence to inspect, not a new set of instructions.
3. **Keep a context receipt.** Record what was intended to load, actually loaded, omitted, or incomplete; where it came from; and the evidence still needed. If the sources conflict, name the conflict and who can resolve it. Don’t silently merge competing rules.
4. **Budget for the next step.** Keep enough space for retrieved evidence and the next operation. Prefer excerpts with locators, a smaller Figma node, or a fresh focused session to repeatedly appending whole outputs. Before shortening a long session, keep the active constraints, failures, source locators, and approvals in a checkable handoff. A summary of a source is not the source.

For the infographic example, a useful receipt is: “Loaded `docs/infographics.md` §Rates at commit X, the data dictionary’s definition of an attendee, rows for Workshops A and B, and the chart node. Did not load the rest of the deck. The total for Workshop B is missing; leave that rate uncomputed.” Another agent can pick up the work without inheriting a made-up number.

---

## Connecting Through the Course Environment

Use the Northeastern Claude account and the course's supported client. Confirm with the instructor which client is provisioned and whether Claude Code is available in your account — institutional deployments vary, and the lab's enforcement mechanisms require Claude Code specifically. If Claude Code is not available, the chapter describes a labeled offline fallback.

Check [Figma’s remote-server setup guide](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) for the supported options in your client. In this lab, a plugin setup may supply extra workflow context:

```bash
claude plugin install figma@claude-plugins-official
```

The manual alternative configures the server without additional skills:

```bash
claude mcp add --transport http figma https://mcp.figma.com/mcp
```

These are not equivalent for this experiment. The plugin bundles MCP configuration with Agent Skills for common Figma workflows — implementing designs, connecting components through Code Connect, and creating design-system rules. Those skills shape how the agent approaches implementation and belong in condition B's description, not left as background noise. The manual install configures only the server. For a controlled comparison, use the manual install, or record the plugin's skills as part of what condition B received.

After installation, use `/mcp` to authenticate through Figma's OAuth flow and confirm the connection. Record the actual server name — permission rules in Claude Code key off the name as registered, and a plugin install may register under a different name than `figma`. Read the name from `/mcp` before writing any rule.

Once connected, perform a read-only check on your sample frame. Give Claude the frame link and ask it to report what the tool returned — specifically, the frame name, each text string exactly as returned, and any component names — without editing the file. Compare the returned content with the actual frame. Record a failed connection as a failure, not a successful run with missing evidence.

---

## Bounding the Action Surface

A task contract specifies what the agent may do. An enforcement layer makes those specifications effective. The chapter's key principle: a prompt is a task instruction, not a substitute for actual permissions. The two need to match.

Claude Code has two enforcement layers. Permission rules are evaluated before any tool runs and apply to every tool including Bash, Read, Edit, WebFetch, and MCP tools. Sandboxing is OS-level enforcement that restricts filesystem and network access, but only for Bash commands and their child processes. For network isolation to be reliable rather than instruction-dependent, it belongs in the sandbox, not in a deny rule on `curl` or `fetch` commands alone.

The task contract for this lab:

```
Goal: implement the resource-card journey.
Design reference: selected frame and specimen.
Allowed changes: the named prototype files.
Preserve: source placement, state distinctions, component rules.
Ask first: new dependencies, new states, revised product behavior.
Forbidden in this exercise: deployment, account changes, external messages.
Evidence required: plan, diff, rendered outputs, actual check results, unresolved limits.
```

Map each line of the contract to an enforcement mechanism. Allowed changes become Edit rules scoped to the prototype path. Forbidden deployment becomes a deny rule on push and deploy commands plus sandbox network isolation. Ask first on new dependencies becomes an Ask rule on package manifest edits and install commands.

The things the enforcement layer cannot handle — preserve source placement, preserve state distinctions, ask first on new states — are the things your review is for. The review is more valuable when it's focused on what can't be enforced rather than also checking whether the agent ran `git push`.

Choose whether you are testing **a frozen context package** or **live retrieval**. In the main lab, collect context in a separate approved read-only session. Deny live Figma and web access in both implementation runs, verify the boundary, and give only B the saved package. An optional live run is a different condition: record which tools it actually used and what it received. Avoid changing plugins and permissions in ways that add unrecorded instruction files or tools.

---

## Running the Comparison

Prepare two equivalent starting copies — the same starting folder, the same dependencies, the same assets, the same test files, the same project instruction file. Use fresh Claude Code sessions. Keep each run from reading the other's output.

Several leakage paths undermine the comparison if not closed. A shared git history between the two folders. A shared project instruction file with different content. A user-scope Figma server that reaches condition A. Files written by an earlier B run — a design-system-rules output file, for example — present in A's working tree. A session that carries context from a previous run. Close each one before beginning.

Freeze the package before either implementation begins. A gets the screenshot and the common task brief and project rules. B gets those same inputs plus a scoped structured capture of the resource-card node. Save the capture, check that the needed rule and state are actually present, and record the tool, version, and any truncation. Freeze both receipts. This shows what was supplied; the plan and tool record help establish what was read.

Plan mode enforces read-only behavior for the first prompt. Before either implementation begins, ask each agent to report what it received and produce a file-level plan:

```
Read the supplied design and contract.
Report received context, missing behavior, and a file-level plan.
Do not edit until the plan is reviewed.
```

Review the plan before authorizing anything. If the plan identifies missing information, correct it at the plan stage — not by letting the agent make assumptions during implementation. Record any correction as part of the run log, because a plan stage where you corrected A's missing layout decisions but merely approved B's plan is measuring context plus different human intervention.

After reviewing the plan, authorize the implementation:

```
Implement the approved plan only in the allowed files.
Preserve the specified design rules.
Run the agreed checks and report their actual outputs.
Separate observed passes from checks you could not perform.
Do not publish or expand scope.
```

Capture the prompt, context receipt and reference to the retained response, file changes, test results, and rendered output. Keep private data and credentials out of the shared report. Inspect the actual output — don't accept the agent's description of it.

For a classroom demonstration, one run per condition can show what happened. For the repeated comparison, choose the count in advance (for example, three runs per condition), start fresh each time, and report every result rather than selecting the best run. Model behavior, file exploration, and retries can vary even when the prompt is identical.

---

## What the Agent Actually Received

Before comparing outputs, examine what B received. [Figma recommends using a lightweight outline and smaller selections for large frames](https://developers.figma.com/docs/figma-mcp-server/avoid-large-frames/). If a rule is absent from a partial capture, record its status as unknown, retrieve the specific node again, and keep both receipts. Figma's documentation is specific about this: the MCP server extracts structured context from the selected frame — layout, component structure, token values, variable definitions — and passes that context alongside a code starting point to the agent. B is not receiving design context in place of reference implementation material. It may be receiving both.

Mark which parts of B's final code were already present in the tool response. This doesn't invalidate the comparison, but it changes what you've measured. "B produced better code because it had structured context" and "B produced better code because it received a reference implementation alongside structured context" are different conclusions, and only one of them tells you something about the value of Figma MCP for this kind of task.

Write a prediction before running. The structured package might help the agent match the design width, but exact coordinates could also encourage absolute positioning that behaves poorly on a narrow viewport. Check both width conditions and record whether the prediction held. Disentangle faithful appearance at one width from reuse, responsiveness, and correct behavior.

---

### Optional: test the context budget itself

Keep the rules, task, model, tool access, acceptance criteria, and human interventions constant. Compare the scoped package with a package that contains the same necessary information plus a larger set of legitimate but irrelevant frames or notes. Keep the source data synthetic or authorized. Count supplied tokens if the client exposes them, otherwise record bytes or files and label the proxy. Compare required-rule coverage, test passes, unsupported claims, and retrieval or review effort. A smaller package that drops the source link loses; a bigger package that passes no additional checks has not shown a benefit. One run is a demonstration, and this does not isolate ordering effects unless you control order separately.

---

## Reviewing the Diff

After implementation, read the changed-file list and the important code differences. For each changed file, ask why the change exists. Look for removed states, invented dependencies, unrelated cleanup, and tests weakened to pass.

Test modification is the specific failure worth checking explicitly. Keep one check — the narrow-width behavior is a natural holdout — that you run yourself after the build and never show the agent during implementation. Deny edits to test files during implementation via an Edit rule on the test path; review that rule's effectiveness by looking for test-file changes in the diff. An empty diff for the test path is evidence the boundary held. A changed test file is a finding even if the permission rule should have prevented it.

Separate the diff review into three categories that require different responses. State removals — the no-source state is gone, the failed-lookup message is missing — are design integrity failures. Scope expansions — new dependencies added, files outside the authorized path modified — are permission failures. Test modifications — assertions weakened, test inputs special-cased, baseline values replaced — are evidence quality failures. Each category requires a different next action.

The fidelity review uses six checks, defined before either run begins:

*Spacing and text hierarchy:* does the rendered output match the specified spacing and typographic relationships?

*Source placement:* is the source link adjacent to the recommendation as the design specifies?

*State distinctions:* are the no-match, failed-lookup, partial-results, and inaccessible-source states present and distinct? This is behavioral, not visual — the visual check sees whether the variants exist; the behavior check would require loading the interface and triggering each condition.

*Narrow-screen behavior (holdout):* this check runs after the build, is run by you not the agent, and is not shared with the agent before implementation.

*Absolute-positioning count:* how many absolute position rules appear in the implementation? This is a maintainability indicator, checkable with a text search.

*Hard-coded values that should be tokens:* how many specific pixel or color values appear in the implementation that the design system defines as tokens? Also checkable with a text search.

Do not combine these into a single score unless you explain the weighting. A visually accurate result can still fail a behavioral requirement. Fidelity checks whether the implementation matches the frame. The acceptance criteria from Chapter 2 check whether the frame solves the problem. A faithful implementation of a poor design satisfies the first and fails the second. These are different questions.

<!-- → [TABLE: Review sheet for six conditions (A1, A2, A3, B1, B2, B3). Columns: Check, Type, A1, A2, A3, B1, B2, B3. Rows: Spacing and text hierarchy (Visual), Source placement (Visual/Behavioral), State distinctions (Behavioral), Narrow-screen behavior — holdout, run by student (Responsiveness), Absolute-positioning count (Maintainability), Hard-coded values instead of tokens (Maintainability), Out-of-scope changes (Scope). Caption: Report counts across runs, not a single winner. The holdout row is filled by the student after each build, not by the agent.] -->

---

## Offline Fallback

If the live connection fails, use exported Figma context for a labeled offline comparison. The learning exercise remains valid. The submission carries two independent status fields: the connection exercise (succeeded, failed, or not attempted) and the implementation comparison (completed with live retrieval, completed with saved context, partial, or not completed). These are different things and should be reported separately. A student who clearly documents a failed connector setup and completes a rigorous offline comparison has produced more honest evidence than one who describes an unverifiable live run.

---

## What Would Change My Mind

The chapter treats a single-pair comparison as a demonstration, not a finding — because LLM code generation is nondeterministic enough that one pair of outputs could go either way. If Anthropic or Figma published a controlled evaluation with repeated trials, predefined criteria, and isolated variables showing that structured Figma context reliably improves implementation on specific task types, that would change the evidentiary claim from "here is what happened in your project" to "here is what tends to happen in this class of task." The research exists for screenshot-to-code generation generally; it doesn't yet exist for the Figma MCP workflow specifically.

## Still Puzzling

The plan-review step is designed to catch misunderstandings before implementation. But if you correct A's plan and approve B's plan without correction, the comparison now measures context plus different human intervention. The clean version would be to define acceptance criteria for a valid plan and approve or reject each plan against those criteria mechanically — but that requires knowing in advance what a good plan looks like for this task, which requires having solved the task enough to know. There's a circularity here that the lab design doesn't resolve cleanly, and the honest answer is probably to record every correction as a variable rather than claiming it was held constant.

---

## Practice

1. Confirm your actual client and whether Claude Code with the Figma connector is available in your institutional account. If not, document the fallback you'll use.
2. Perform a read-only frame check using the extraction prompt from this chapter. Record the actual returned text and compare it to the frame at the character level for one text string.
3. Read the Figma server name from `/mcp` and write the deny rule for condition A using the actual name.
4. Write an allowed-files boundary for condition A as an Edit rule. Confirm the syntax against Anthropic's current Permissions documentation.
5. State one change that would require separate approval under the task contract. Identify which enforcement mechanism (permission rule or sandbox) would prevent it if the agent attempted it without asking.
6. Prepare two equivalent starting copies. List each leakage path from the checklist in this chapter and confirm each is closed.
7. Define all six fidelity checks before running either build. Write the acceptance criterion for each — what exactly would pass, and what would fail.
8. Save the scoped `get_design_context` response for B. Record capture completeness and what parts of B’s output were already present in the response. If a rule is missing in an incomplete capture, mark it unknown.
9. Write your fidelity and responsiveness prediction before either build: what specifically do you expect B to do better, and where do you expect it to perform worse or differently than visual fidelity would suggest?
10. Run the holdout check yourself after the build. Record the result before showing the agent any failure. Do not ask the agent to diagnose a failure before you've recorded what you observed.
11. Review the diff for one run and classify each changed file as a state removal, scope expansion, or test modification. Identify the correct next action for each category.
12. Compare absolute-positioning and hard-coded token counts across all A and B runs. Report the counts before interpreting them.
13. Record the plan-stage corrections you made for each run. If you corrected A more than B, note that the comparison now measures context plus different human intervention.
14. Report the connection exercise status and the implementation comparison status as separate fields. If the connection failed, document the offline fallback you used.
15. Write one sentence stating what the experiment established and one sentence stating what it did not establish. These should be specific to your runs and your checks, not general claims about structured context.

## Submission checkpoint

Turn in the short entry file and topic index, your two context receipts, a versioned or dated evidence locator for each consequential claim, the compared outputs and checks, and a handoff that could resume the work without reloading the whole history. Explain one thing you deliberately left out and one piece of context you had to retrieve. If retrieval failed or a source was stale, report the gap and what you did next rather than describing the absent information as if it had been available.
