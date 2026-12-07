# Chapter 2, Problem Design and Conducting AI Inquiry
*Use AI to widen the search. Keep the evidence, the choice, and the responsibility with people.*

Before you write a single line of code, before you open Figma, before you prompt Claude to generate anything at all, there is a question that will determine whether the work you're about to do is worth doing.

Not "can we build this?" That one is almost always yes. The interesting question is "is this the problem?"

Here is a concrete example. Imagine a team observes one student open three course-resource pages before selecting one. The example is fictional; in your own project, record what actually happened. But it doesn't tell you what the problem is. One interpretation: the labels aren't distinctive enough, so students are hunting. Another interpretation: students are comparing options, which is exactly the behavior you'd want to see. A third: the index is fine, but the descriptions are too thin to assess relevance without opening the page.

Three different problems. Three different interventions. One of them might call for an AI recommendation engine. One might call for a comparison interface. One might call for a better copywriter and an afternoon of editing. None of that is determinable from the observation alone.

The mistake is treating "students open multiple pages" as a problem statement rather than a signal that needs interpretation. This chapter keeps the observation, the interpretation, and the proposed intervention separate until there is enough evidence to connect them.

---

## Decide what to delegate before formulating the problem

Chapter 1 showed how a back-end engineer can draft a screen or a designer can analyze a dataset. That wider reach matters here, too: AI can suggest a framing you would miss from inside your own specialty. But an assistant that can write a good brief can also write one for a problem nobody has. Decide which parts of the inquiry you can delegate before opening the assistant.

| Step | Ask AI to help with | The human owns | Keep AI out of |
| --- | --- | --- | --- |
| Observe | Organize authorized, de-identified notes; flag unclear entries and link back to the original. | Decide what to observe; collect evidence appropriately; check notes against what happened. | Inventing observations, interviews, quotes, or demand; reading restricted material or contacting people on its own. |
| Interpret | Offer competing explanations and name what could distinguish them. | Compare explanations with the record and hear from affected people. | Turning a plausible explanation into a diagnosis or inferring intent from clicks alone. |
| Frame | Critique two framings you wrote; propose genuinely different ones, including one without runtime AI. | Decide whose problem matters, which tradeoffs are acceptable, and which framing to investigate. | Picking the final problem or quietly turning a user need into a reason to build an AI product. |
| Plan inquiry | Flag leading questions, draft a pilot, and suggest observations that could disconfirm a hypothesis. | Approve the inquiry, run it with real people where appropriate, and decide what evidence would change the plan. | Treating simulated participants as findings or overwriting contradictory evidence. |
| Set the bar | Draft acceptance checks; show how a metric could improve while the experience gets worse. | Set the threshold, choose the independent check, write the decision rationale, and approve or stop the project. | Setting the standard for its own output, serving as the only verifier, or declaring the work ready. |

Use five questions to make that assignment on your own project:

1. **Where does the information come from?** Use authorized records or observations for claims about a specific audience. If the information is missing, ask for a way to gather it, not a guess to fill the gap.
2. **Can I check the output without redoing the whole task?** A short list tied to ledger entries is easier to check than a seamless synthesis. If checking costs more than the first pass saves, narrow the task or do it yourself.
3. **Could my checker miss the same thing?** Another model can surface objections, but model agreement is not new evidence about students. Check the actual notes, ask someone to try the task, or run a controlled comparison.
4. **Who bears the consequences?** The person with the authority and context to own the decision chooses whose needs come first, what counts as success, and when to stop. A recommendation from AI does not transfer that responsibility.
5. **Do I need to learn how to do this myself?** In this course, write two initial framings and one observation that could make you change your mind before asking AI. You need enough practice to spot a bad framing later and explain your own without the model.

There is research behind giving AI room to generate options. In [a blinded study of NLP research ideas](https://arxiv.org/abs/2409.04109), expert reviewers rated AI-generated ideas as more novel, but somewhat less feasible. That was a judgment of proposals in one field, not a test of which proposal would work for your audience. For the course project, treat a novel framing as a candidate to investigate.

### Worked decision: What do three clicks tell us?

1. **Human first pass.** Record that one student opened three resources before choosing. Write two explanations: the descriptions did not tell them enough, or they were deliberately comparing options. Before talking to AI, write down a check: watch another student choose a resource for a named assignment, then ask, “What information made you choose that one?”
2. **AI critique.** Give the assistant the de-identified note and both framings. Ask it for a rival explanation and a check. It might suggest that the student was looking for a particular example, not struggling with navigation. Keep that as a hypothesis. Reject “students are confused by the catalog” as a finding: one click sequence does not establish confusion or how widespread it is.
3. **Human decision.** There isn’t enough evidence to commit to a recommender. Start with a small comparison of the existing labels and rewritten descriptions. If students can identify a suitable resource and explain their choice using the revised descriptions, favor the simpler change. If students can find candidates but cannot distinguish their content, test a side-by-side view. If the next observation does not distinguish the explanations, keep the problem open. None of these are outcomes from actual participants; they show what a decision conditional on evidence looks like.

AI can challenge the decision. The student has to write and defend the rationale in their own words: which evidence mattered, which alternative they declined, and what would make them change course. A reviewer can disagree with your choice and still see that you made it for a defensible reason.

---

## The Three Questions You Are Actually Answering

Problem design isn't one question. It's three, and they require different kinds of evidence.

The first is: is there a consequential difficulty? Not "could someone have trouble with this?" but "does this specific audience encounter a problem worth addressing, and do you have evidence for that?" An invented persona doesn't answer this question. A polished pain-point paragraph doesn't answer it. Look for recent evidence from people who encounter the situation: observed behavior, documented workarounds, or recorded failures.

The second is: could this intervention help? Even if the difficulty is real, a proposed solution is a hypothesis. The fact that students struggle to find resources doesn't establish that an AI recommendation engine will help them find better ones. It might. It might make things worse by adding a relevance-framing layer that sounds authoritative and misleads. This question requires comparing the proposed change against the current experience and against alternative approaches, including the non-AI alternatives most teams never seriously consider.

The third is: does the implementation meet the specification? This is the question acceptance criteria answer. It's entirely different from the first two, and conflating it with them is how teams end up with software that passes all its tests and doesn't solve anything.

A passing link test establishes that a source opens under tested conditions. It does not establish that students needed the recommendation, or that the resource selected was actually useful for the task. These are separate findings. Keeping the three questions separate isn't bureaucratic overhead, it's how you avoid spending six weeks building something that answers the third question while leaving the first two open.

<!-- → [TABLE: Three-row table. Columns: Question, What answers it, What doesn't answer it. Rows: Is there a consequential difficulty? (Observed behavior, documented workarounds, recorded failures, invented personas, plausible pain-point paragraphs), Could this intervention help? (Comparison with current experience and alternatives, prototype inquiry, the fact that difficulty exists, software passing its tests), Does the implementation meet the specification? (Schema checks, reproducible examples, link tests, controlled cases, positive participant comments, outputs that look right). Caption: The three questions require different evidence. Acceptance tests answer only the third one.] -->

---

## Separation of Observation, Interpretation, and Suggestion

There is a discipline that makes the difference between evidence and wishful thinking visible: keeping observations, interpretations, and suggestions in separate fields, so each can be evaluated on its own terms.

An observation records what someone did, what they reported, or what an inspected source contains. Not what you think it means, not what you think should change, what was seen or said or found.

An interpretation proposes why that observation might matter. It is explicitly a hypothesis, not a finding. And because interpretations are hypotheses, the honest move is to generate at least two competing ones before committing to either.

A suggestion proposes what to do about it. It follows from an interpretation, but it is one possible response to it, not the inevitable conclusion.

Here is why the separation matters. Suppose you observe that a participant opened three resource pages before selecting one. Without discipline, this becomes: "Users are confused by the navigation, we should add AI recommendations." That sentence collapsed an observation into an interpretation into a solution in a single move, and the interpretation selected was the one that justifies the solution you were already planning to build.

With separation:

The *observation* is: a participant opened three resource pages before selecting one.

One *interpretation*: the labels may not adequately distinguish the resources.

A *competing interpretation*: the participant may have been comparing useful options deliberately.

The *needed evidence*: ask the participant what information guided the selection, and inspect the three pages they opened.

The *suggestion*, held in reserve: if the first interpretation holds, add a relevance statement; if the second, build a comparison view; if neither, look at the descriptions themselves.

The evidence ledger is where this discipline lives. One entry per meaningful claim. Every entry has a type, observed behavior, self-report, document, tool result, or generated hypothesis, a source and date, a locator, what was observed, an interpretation, at least one alternative explanation, and what the entry does and doesn't establish. If the origin is Claude, the type is "generated hypothesis." That label is not a dismissal; it is an accurate description of what the entry is and how much weight it can carry.

<!-- → [TABLE: Evidence ledger entry structure. Fields and example content: ID (EV-001), Type (observed behavior), Source and date (voluntary participant session, 2026-09-15), Locator (session notes, timestamp 14:32), What was observed (participant opened three resource pages before selecting the second one), Interpretation (labels may not distinguish resources adequately), Alternative explanation (participant may have been comparing options), What this supports (at least one participant engaged in multi-page exploration), What this does not establish (how common this is, whether it represents difficulty or deliberate comparison), Next check (ask participant what information guided the final selection). Caption: One entry per claim. Generated hypotheses are labeled as such. The "what this does not establish" field is not optional.] -->

---

## Why Synthetic Participants Aren't Evidence

Here is a move that feels like research but isn't: opening a conversation with Claude, describing your audience, and asking it to simulate what that audience would say.

The outputs are fluent. They're structured. They use the right vocabulary. They sound like user research. They are not user research.

In [a study comparing identity-prompted models with human responses](https://www.nature.com/articles/s42256-025-00986-z), Wang, Morgenstern, and Dickerson found that model responses sometimes tracked outsiders’ impressions more closely than participants’ own responses and showed less variation within groups. Even an articulate simulated student cannot tell you why the person in your session opened three pages.

Five AI conversations that agree with one another can help you generate questions. They add no new observations of your audience.

There is a legitimate use for synthetic participants: piloting your interview questions. Ask Claude to play a respondent and notice where your questions lead the witness, where they are ambiguous, where the framing supplies the answer. Then revise the questions. That is using the model as a diagnostic instrument, not as a data source. The resulting outputs still go in the ledger as "generated hypothesis." They do not become findings because they arrived through a persona.

If you don't have access to actual participants before this submission, the honest move is to document the gap. State what inquiry would be needed, what it would test, and what it can't be replaced by. An honest gap with a relevant inquiry plan is more informative than a fabricated finding dressed as evidence.

---

## Three Framings That Are Actually Different

The chapter on the Creative Engineer introduced the four-verb loop: Ideate, Build, Brand, Ship. The work of Ideate is choosing which problem deserves attention, and to do that honestly, you need alternatives that are genuinely different, not the same idea wearing different clothes.

Here is the test for whether two framings are actually different. They need to change at least two of three things: the objective (what outcome you're trying to produce), the intervention (what you would actually build or change), and who controls the decision.

For the resource assistant running example, three distinct framings:

The *discovery* framing proposes a recommendation system. The objective is helping students identify relevant resources. The intervention is an interface that accepts a query, matches against an approved catalog, and surfaces candidates with explanations. The student selects. The system proposes. The people who maintain the catalog and approve what counts as eligible control what the system can recommend.

The *comparison* framing proposes a different interface. The objective is helping students evaluate candidates side by side. The intervention exposes meaningful differences between resources so the student can judge. The student compares and decides. Nothing is ranked; everything is displayed. The intervention changed, and so did what the student does with it.

The *navigation repair* framing doesn't build an AI system at all. The objective is making the existing course resource index findable. The intervention is editing the descriptions, labels, and category structure so students can locate what they need without a recommendation engine. A maintainer keeps it accurate. The runtime AI involvement is zero.

The third option is not a lesser version of the project. For some difficulties, it is the superior one. A curated index with accurate descriptions has no hallucination failure mode, no relevance-leniency problem, and no ongoing maintenance cost from a model layer. If the actual difficulty is "the descriptions are too thin," the third framing is the better engineering choice, not a fallback.

Draw all three as FigJam journeys at identical levels of detail. If one is three nodes and two are labels, you're not comparing framings, you're comparing polish. The polished one will win by presentation, and you'll have learned nothing about which framing is better for the problem.

<!-- → [TABLE: Three-row table. Columns: Framing, Objective, Intervention, Decision control, New responsibility created, A question that could weaken it. Rows: Discovery (identify relevant resources, recommendation system, system proposes, student selects, explain relevance accurately, What if students need to compare, not find?), Comparison (evaluate candidates, side-by-side interface, student compares and decides, keep comparison dimensions meaningful, What if no two resources are close enough to compare?), Navigation repair (make index findable, edit descriptions and labels, student browses, maintainer updates, sustain accurate descriptions, What if the descriptions are fine and students just don't know to look?). Caption: All three change the objective, intervention, and decision control. All three are genuine alternatives. None of them is obviously right before inquiry.] -->

---

## Conducting the Inquiry Without Creating an Echo Chamber

Write your own brief first. Then ask the assistant to attack the reasoning, not to grade the idea. [Sharma and colleagues](https://arxiv.org/abs/2310.13548) found that models can bias their feedback toward the user’s preferences. A neutral presentation may avoid cueing the answer you want; it does not make the critique independent. Requiring evidence locators gives you something to check.

```
ROLE: Critique this draft problem framing. Do not decide or build.
INPUTS: Use only the authorized, de-identified brief and ledger below.

1. For each key observation, give a competing interpretation.
2. Offer materially different framings, including one without runtime AI.
   For each, name who benefits, who bears a cost, and one observation
   that could weaken the case for it.
3. Flag leading questions and propose a neutral check.
4. Cite the ledger ID for each claim about this audience.
   Label unsupported explanations HYPOTHESIS. Mark missing facts UNKNOWN.
   If we need a missing fact to choose, state how a human could check it.

DO NOT invent participants, quotes, findings, or permission to use data;
contact anyone; choose the final problem; set the success threshold;
declare the brief ready; or start implementation.
OUTPUT: A comparison and a list of evidence gaps for the human owner.
```

Then inspect the result. Watch for renames, "resource assistant" becomes "learning copilot" without anything changing about the objective, intervention, or decision control. If the name changed but the behavior is identical, reject the rename. Watch for claims without ledger IDs. A confident-sounding diagnosis of user behavior that has no entry in your ledger is a generated hypothesis, regardless of how plausible it sounds.

The critique itself is not a finding. It is a set of hypotheses and reframings that are worth evaluating. Evaluate them against the evidence, not against how well they were argued.

---

## Turning Assumptions Into Inquiry

Every framing rests on assumptions. The question is whether those assumptions are visible, and whether you've specified what would make you reconsider them.

This is not a philosophical exercise. It is a practical one. If you cannot state what evidence would change your framing, you cannot design inquiry that would actually challenge it. And if your inquiry cannot challenge your framing, it is not research, it is confirmation.

For each key assumption in your brief, work through three steps. First, state the assumption explicitly: "We assume students cannot distinguish resource descriptions adequately from the current labels." Second, name the observation that could weaken it: "If a participant, asked to select a resource for a specific task, correctly identifies the relevant one and explains why using the label information alone, the assumption is weakened." Third, decide what that would mean for the framing: "If the current labels already work in that situation, don’t commit to rewriting or recommending on the strength of this assumption. Check another explanation or narrow the audience."

This structure, assumption, disconfirming observation, decision implication, converts an untested belief into a testable hypothesis. It also makes the inquiry useful: you're not just gathering feedback, you're running a test with a known decision at the other end.

One specific assumption worth testing for the discovery framing: that AI relevance explanations help students make better selections. In [Bansal and colleagues’ decision tasks](https://arxiv.org/abs/2006.14779), explanations increased acceptance of AI recommendations whether or not they were correct. An explanation that sounds authoritative makes a wrong recommendation more persuasive, not less. If you plan to generate relevance explanations, "explanations present" is not an acceptance criterion, "explanations that improve appropriate selection" is the criterion, and it requires an evaluation design that can distinguish the two outcomes.

<!-- → [TABLE: Four-row table. Columns: Candidate assumption, Observation that could weaken it, Decision if assumption fails. Rows: Students can't distinguish resource labels (participant identifies correct resource using label alone and explains why, shift to comparison or navigation repair), Relevance explanations improve selection (reader becomes more confident while selecting a less appropriate resource, revise or remove explanations), Recommendations outperform the current index (index supports the task equally with less maintenance, prefer index repair or narrow use case), Source availability is the obstacle (relevant resources available but students can't assess their content, reframe around comprehension or prerequisites). Caption: An assumption without a specified disconfirming observation is an untested belief, not a hypothesis.] -->

---

## Metrics That Improve While the Experience Gets Worse

Before you write acceptance criteria, there is a question worth asking about each metric you're considering: how could this number go up while the actual experience gets worse?

This is not a rhetorical question. It has specific answers for the resource assistant.

Recommendation click-through could rise because the explanations became more persuasive, not because the recommendations became more relevant. A more confident-sounding explanation makes people more likely to click, whether or not the resource is a good match.

The no-source rate could fall because the system became more willing to call things relevant, not because coverage improved. A system can produce fewer no-match responses simply by lowering the bar for relevance. Check how many of the extra matches actually fit.

Time-to-first-resource could fall because students stopped comparing options, which the observation table identified as possibly the useful behavior you're trying to support.

For each metric you plan to use, identify the failure mode: the condition under which the metric improves without the underlying outcome improving. Then design a companion check that would catch that failure. The companion check for click-through is inspecting which resources were selected and whether they were appropriate for the task. The companion check for the no-source rate is a negative test set, a list of questions you've determined in advance have no eligible match, and running the system against it to see what it produces.

Write exclusions with a reason and a reconsideration condition. "No generated relevance explanations in this version because we don't yet have an evaluation design that can distinguish helpful from persuasive" is an actionable exclusion. It names the gap, explains why it isn't yet filled, and identifies what would change the decision. "No AI mistakes" is not an exclusion, it's an aspiration, and you can't establish it with a small test suite.

---

## The Opportunity Brief

The brief is a provisional argument for investigation. It is not proof of demand. It should not sound more certain than the evidence supports.

```
For [audience] attempting [task] in [situation],
the current experience creates [specific difficulty].
Evidence: [ledger IDs]
Status: [observed / documented / generated hypothesis / none]
Affected by failure: [person or role, and how]
Decision owner: [who decides what counts as success]
We propose: [bounded change]
Alternatives considered: [other framings and why not]
Constraints: [limits that change the choice]
AI may assist with: [bounded task, permitted inputs, output, human check]
AI must not do: [excluded decisions, data, and actions; stop condition]
Exclusions: [what the proposed product will not do, and why]
Human rationale: [why I chose this framing, which alternative I declined,
                  and what evidence would make me change course]
Acceptance criteria: [observable behavior and inspection method]
We would reconsider this framing if: [specific disconfirming evidence]
Next inquiry: [what would be done, by whom, under what procedures]
```

If the difficulty hasn't been observed, write "We hypothesize that…" and specify the inquiry that could establish whether it occurs. If the evidence field has no entries, write "none, research gap." Do not fill gaps with plausible language.

A provisional brief for the discovery framing would apply those constraints honestly: it states what evidence exists (an authorized resource catalog, inspectable), what evidence is missing (participant observation, evaluation of generated explanations), and what would change the scope decision (if index repair resolves the difficulty, or if inquiry shows the difficulty doesn't exist). The alternative framings are documented. The exclusions explain why generated relevance explanations are deferred rather than included.

That combination, a bounded proposal, visible gaps, documented alternatives, explicit conditions for reconsideration, is more useful than a confident brief built on invisible assumptions. A brief that knows what it doesn't know is a brief that can be tested.

---

## What Would Change My Mind

Keep simulated participants in the pilot, separate from the evidence about your audience. It would become less restrictive if we had reliable methods for specifying the exact conditions under which simulated outputs match real-participant behavior for a particular kind of question. The problem is that "sometimes possible under controlled conditions for specific question types" is not the same as "safe to use in a student project about a local audience's navigation behavior." Until the scope conditions are better understood, the conservative rule holds.

## Still Puzzling

Presenting the brief neutrally may help avoid signaling the answer you want. What's less clear is how much it actually moves the needle in practice versus simply feeling like it should help. The study by Sharma and colleagues demonstrates the problem exists. It doesn't establish that a neutral prompt removes that bias from a student session. The structural check, require ledger IDs for every factual claim, is probably doing more work than the framing change, and it's worth being honest that neither of these makes the problem go away. They make it more visible.

---

## Practice

1. Rewrite a solution-first brief as a task-first brief using the template in this chapter.
2. Identify an affected person omitted from your first version, specifically, someone who bears the cost of your proposed success metric.
3. Separate one observation from two competing interpretations. Do not resolve the competition until you've named what evidence would settle it.
4. Label every generated hypothesis in your ledger. If anything from a Claude conversation is in your ledger without that label, add it.
5. Design a question for a participant that doesn't suggest its own answer. Pilot it through Claude playing a respondent and note where the question led the witness, then revise.
6. Produce the non-agentic alternative to your proposed framing at the same level of detail as your preferred option.
7. State a constraint that changes your preferred framing. Not a feature limit, a constraint that would make a different framing the better choice.
8. Write your brief before running the inquiry prompt. Inspect the response for renames versus reframings, then open each cited ledger entry to check whether it supports the claim.
9. Write one positive and one failure acceptance criterion, each with a specific inspection method. Confirm the failure criterion would catch the failure mode you're most worried about.
10. Identify one metric in your evaluation plan that could improve while the experience gets worse. Name the companion check that would catch it.
11. Preserve your original brief alongside the revised one. Note what changed and what didn't, and whether any Claude contribution survived contact with the evidence.
12. Defend your scope decision to a peer using only the evidence ledger. If you can't, identify which assumptions need inquiry before the scope is defensible.
13. Build a negative test set: five questions for which no eligible resource exists. Use it as a quality check on whatever matching approach you plan.
14. For one claim in Claude's critique, check whether it has a ledger ID. If it doesn't, label it generated hypothesis and evaluate whether it's worth testing.
15. Write the condition under which you would abandon the AI component of your proposal entirely. State what specific evidence would make the non-agentic alternative the better choice.

## Submission checkpoint

Turn in your initial framings, the revised opportunity brief, the evidence ledger, and a short delegation record. Show one AI suggestion you used or rejected and why. Name one task that stayed human, one task AI was explicitly barred from doing, and one independent check that could overturn your current framing. If the evidence is missing, submit the inquiry plan and keep the decision open. You do not need to build a product for this checkpoint.
