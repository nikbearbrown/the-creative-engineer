# Chapter 3: Defensible Decisions

*When AI makes three designs cheap to build, choosing one is part of the work.*

An AI assistant generates three React prototypes for a course-resource finder in an afternoon. One opens with a search box. One opens with a list of assignments. One puts resources in two columns so students can compare them. All three look good in a screenshot. Which one should go in front of students?

“It looked best” might explain why you liked one. It does not explain why it fits the task. “Claude recommended it” tells us where a suggestion came from. It does not tell us why you accepted it. And “I didn’t write the React” doesn’t excuse you from knowing what happens when a student gets no results. Whoever accepts the prototype owns the decisions it embodies, including decisions the AI made by default and nobody thought to question.

A **defensible decision** is a choice another person can understand, inspect, and challenge. You can name the alternatives, explain what mattered, show what you checked, and say what would make you reconsider. A colleague can look at the same evidence, weigh the tradeoffs differently, and defend a different choice. The goal is to make the reasoning visible enough that you can have that conversation.

## Say what kind of reason you have

A personal preference, an accessibility criterion, and a usability finding can all belong in a decision record. They don’t establish the same thing.

| Kind of reason | What you can say | What to show |
| --- | --- | --- |
| Personal taste | “I chose the warmer accent because I like the quieter palette. Both versions passed the same checks.” | The two versions and the author’s stated preference. No need to invent user demand. |
| Design intent | “I put the source beside the recommendation so readers can inspect it without hunting.” | The screen and a trace from recommendation to source. If you haven’t observed readers, call the expected benefit a hypothesis. |
| Requirement or standard | “I changed the body text color because it fell below the contrast threshold we adopted.” | The applicable criterion, which states you checked, and the measured result. |
| Observation or data | “In this small walkthrough, two participants reopened the index after trying the search.” | The task, versions, counts, and what people did. Don’t present exploratory observations as a population result. |
| Constraint or tradeoff | “We deferred chat because this release has no reliable way to verify answers outside the approved catalog.” | The actual limitation, who bears its cost, and what would let you reconsider. |

Taste is a valid reason, especially when choosing between options that already meet the requirements. Say whose taste it is. “I prefer this” is an honest statement. “Students prefer this” asks for evidence from students. A requirement works differently: liking the lighter type doesn’t make the contrast ratio higher.

## Case: One catalog, two defensible choices

Suppose the brief from Chapter 2 remains provisional: help a student find an instructor-approved resource for an assignment and see why it is relevant. The approved catalog is the same in both prototypes. So are the sample assignments, the viewport, and the content. The examples here are illustrative, not results from a student study.

- **Search first.** The starting point is a question field. It works well as a candidate for someone who already knows what they’re trying to find. It asks more of someone who doesn’t know the course vocabulary. Keep a browse route visible if the query doesn’t work.
- **Assignment first.** The starting point is the current assignment and its resource categories. It requires less query formulation, but it adds a step for someone who knows a resource by name. Keep direct search available as a secondary route.

Ask the assistant to generate two versions that differ in structure, not merely in styling. Give them the same resources and states. A polished assignment prototype versus a half-built search prototype won’t tell you which structure is better. Draw the content objects and routes in FigJam before generating: assignment, resource, source, and evidence of relevance. Check where each route can go wrong. An empty catalog match, a failed request, and a withdrawn source should not all look like “nothing here.”

Trace the same two tasks through both versions: find a named resource, then choose a resource for an assignment without knowing a title. Before a walkthrough, write down what counts as success: the person selects an eligible source and can explain why it fits, rather than just clicking whatever appears first. Capture wrong turns and sources inspected as well as completion. If you only walked the routes yourself, say so. An AI-generated navigation trace can flag a dead end, but it cannot tell you what a student understood.

Two people can make different choices here:

> **Decision A: Search first for the returning student.** I’m prioritizing the person who knows a title or a topic and wants to get back to it. I accept that writing the first query costs the novice more effort. I kept browse available and would reconsider if returning students routinely failed to find a known resource by a plausible query.

> **Decision B: Assignment first for the student getting started.** I’m prioritizing the person who has an assignment in front of them and doesn’t yet know what to search for. I accept an extra step for known-title lookup and keep search secondary. I would reconsider if students couldn’t identify their assignment reliably or most visits turned out to be repeat lookup.

Both choices can be defensible, but only for the problem and constraints they name. Neither example says the selected version was shown to win. If you haven’t confirmed which audience is primary, treat the choice as provisional and gather evidence rather than pretending the choice settled the question.

## Case: What a standard settles, and what it leaves open

The generated interface uses normal-size gray body text on white. Its first draft uses `#999999` on `#FFFFFF`, about **2.85:1**. The alternative uses `#595959` on white, about **7.00:1**. Under [WCAG 2.2 Success Criterion 1.4.3, Contrast (Minimum)](https://www.w3.org/TR/WCAG22/#contrast-minimum), ordinary body text needs at least **4.5:1** at Level AA, subject to the criterion’s exceptions. For this text, the first pair falls short and the second clears the threshold. Record the foreground, background, threshold, and where you measured them. Then check the implemented page: a token in Figma may not match the rendered color.

The contrast check does not choose the rest of the palette. If two accents both work for their intended uses, choose the one you prefer and record that as taste. And a passing contrast measurement is not a claim that the site meets WCAG. If the AI-generated interface introduced a new button, tab to it in the browser and verify that you can see keyboard focus. [Focus Visible is a separate criterion](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html). Record those checks separately and mark the rest untested.

Notice what the person did here. They didn’t have to manually write all the CSS or the React component. They did have to know which rule applied, inspect the version a reader would actually use, and reject the draft that failed.

## Use AI to create contrasts, not a verdict

1. **Name the decision and its owner.** “Which route should students see first when looking for a resource?” is narrow enough to inspect. Write your first preference and why before asking for options.
2. **Separate requirements from preferences.** Agree on what each candidate must satisfy. Decide which qualities you are willing to trade off and which are nonnegotiable.
3. **Generate two or three genuinely different versions.** Use the same content, task, and test states. For each version, identify the consequential change and what you deliberately held constant.
4. **Run the check that could make your favorite lose.** Inspect the actual build, look back to the source, or have someone attempt the task. Checking the result against the explanation supplied by the same assistant is not an independent check.
5. **Choose, inspect, sign off.** Write the rationale yourself. Name the alternative you rejected, the downside you accept, the limits of your check, and the evidence that would reopen the decision. If you cannot verify a consequential behavior, narrow the scope or leave sign-off pending.

A prompt to use after you’ve made the brief and chosen the evaluation task:

```
Build two local prototypes for the attached task from the same approved catalog.
A starts with search. B starts with the current assignment.
Keep typography, resource records, and fixture cases constant.
Give both versions a match, no eligible match, and service-error state.
Do not add accounts, analytics, live data, or a deployment.

Return the changed files, instructions to run each version, and a way to
trigger each state. List design defaults you chose that I did not specify.
For each version, propose one observation that would count against it.
Do not choose a winner, invent feedback, or mark any version approved.
```

An assistant’s list of files and checks is a starting point. Open the files and try the actual states. Ask the assistant to explain an implementation if you need help, then confirm its account against the version you will be handing over.

## Keep a decision record someone else can inspect

Write a short entry for consequential decisions, not every spacing adjustment. A useful entry fits on one screen and points to evidence instead of reproducing it.

```
Decision, owner, and date:
Audience task and real constraint:
Alternatives tried (links to frames, versions, or commits):
What mattered: requirement / observation / hypothesis / taste:
Check performed, result, and what was not checked:
Choice and why I made it:
Tradeoff I accept, and who bears it:
What AI drafted or implemented:
What I personally verified:
Status (provisional / approved for stated scope / blocked):
What would make me reopen the decision:
```

For a portfolio, put the entry beside the project it explains. A reviewer should be able to get from “I changed the navigation” to the old and new routes, the reason for the change, and the evidence it relied on. The same person should be able to tell what you designed and reviewed and what the AI implemented. If the artifact changes, revisit the decision record and rerun the affected checks. Sign-off on one version is not approval of every later version.

## Practice and submission checkpoint

1. Pick a consequential decision from your project. Before you use AI, write two plausible alternatives and name who is affected by each.
2. Build or sketch two versions at comparable fidelity. Choose at least one check that could disqualify your preferred option and one quality you’re choosing on taste. Make clear which is which.
3. Inspect the result yourself. Where you rely on a standard, cite the criterion and show the check. Where you rely on data, bring the result and its limitations. Where you have no evidence yet, mark the decision provisional.
4. Swap records with a peer. Ask them to make the best case for the alternative you didn’t choose. Revise your record if they find a concern you didn’t account for.
5. Submit the two versions, your decision record, and the evidence you used. In a short discussion without the AI, be ready to show what you accepted, why you accepted it, what you personally checked, and how you would respond if the check failed.

The defense is evaluated on the quality of the reasoning and verification, not on whether you chose the instructor’s favorite design or typed every line of code. You can disagree with the instructor. You still need a decision you can explain, evidence when you make an empirical claim, and ownership of what you turn in.
