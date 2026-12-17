---
name: top-goal
description: "Write or review a Top Goal for a QBR or goals tracker: one narrow value delivery with a positive, sized why, one outcome and 1 to 2 milestones a quarter. Use to draft, narrow or critique goals and milestones. Use roadmap-planning for multi-year sequencing and product-brief for requirements."
metadata:
  type: component
  domain: 1-exploration
---

# Top Goal

## Purpose
Turn a capability, vision or programme into a goal the business can read, track and see finished. A Top Goal is a specific value delivery you commit to, complete and declare done at a quarterly business review. The next goal then widens it. Strategy and foundations stay in the product manager's head and plans, not on the goal.

## Outputs
**Artifact:** One goal block per goal (Goal, Why, Outcome, Milestones, Owner), plus a short note of what moved out to later goals
**Format:** Markdown, or the same four labels on a slide or tracker row
**Audience:** Leadership and the wider business reading a QBR or goals tracker

## Prerequisites
- The value the work delivers and who gets it, even if rough
- Any real incident, pilot or historical number that shows the size of the opportunity
- The current goal wording, milestones and dates when reviewing an existing goal

## Workflow
1. **Name the value, not the capability.** Write the goal as one sentence: what does what, for whom, where. If it describes an area ("act across the platform"), a vision or two programmes at once, it is not yet a goal.
2. **Narrow it.** One product, one user group, one market or pilot. Pick the smallest scope that still matters and can land in one or two quarters. Wider rollout is the next goal, announced once this one is done.
3. **Write the why as value gained.** State the opportunity, not the loss avoided. Do not repeat the goal. Ask "so what?" up to seven times, until the answer is money or a business result someone will invest in.
4. **Size it.** Use history: impact of one incident × how often it happens per site per period × number of sites. Use the market's own expected-impact numbers where they exist. Mark unknowns as `[X]` with the source that will fill them; never invent figures.
5. **Set one outcome.** The number that proves value: baseline, target, where it is read, and against what (baseline period or control group). Name who must accept it.
6. **Choose milestones.** One or two a quarter (monthly is fine), never more than fit on one slide. Each one lets anyone say on track or at risk, and each is a step the business would recognise. Foundational work appears only as a milestone that enables this goal.
7. **Move the rest out.** List items that belong to later goals (expansion, scale features, platform work) so nothing is lost and the goal stays narrow.
8. **Check it.** Run the review checklist below. For a tracker, give every item a target date, a tag, the goal it belongs to, its parent goal if it is a milestone, and an owner; show a comment when an item is At Risk or Blocked.
9. **Word the slide the way the reviewer edits it.** Keep internal tool and system names out of the goal sentence; they belong in milestones or notes. Lead with the product's brand name and shorten what supports it ("Acme Insights and the Data Foundation", not "Insights and the Acme Data Foundation"). Write money as $19K and $7M. Say value comes back with an active word ("sales are reclaimed").
10. **Keep the risks slide to what needs a decision.** Show only the risks that are Blocked or need leadership to decide, usually one or two rows. Name the risk as its state ("SOC2 compliance actions are blocked"). Write the mitigation as the decision needed: who decides, and on what ("whether to move forward, to what degree, and on what timeline"). Leave the owner as `[Name]` if unknown; leave out speaker notes.

For the full coaching behind these rules, read [references/coaching-notes.md](references/coaching-notes.md). For a before-and-after rewrite, read [references/worked-example.md](references/worked-example.md).

## Review checklist
- **Bus test:** if the owner and their manager disappeared tomorrow, would the team know what success looks like?
- **Completable:** can you declare it done at a named QBR, within one or two quarters?
- **Narrow:** one product, one user group, one place; expansion is a separate goal.
- **Positive why:** framed as value delivered, with a sized number and its source.
- **Outcome:** one measure with baseline, target and the reader who accepts it.
- **Milestones:** 1 to 2 a quarter, meaningful to the business, none "in progress" for most of a year.
- **Consistent:** same four labels and order as every other goal, so readers learn the pattern.
- **Less is more:** nothing on the slide that the reader cannot act on or judge.
- **Plain goal line:** no internal tool or system names in the goal; money as $K and $M.
- **Risks are asks:** the risks slide lists only what is blocked or needs a decision, each with the decision and the decider.

## Pitfalls
- **Strategy as goal:** a vision line or capability area → nobody can say whether it is done → narrow to one delivery and keep the vision in planning.
- **Loss framing:** "prevents lost sales" → prevention is invisible and people discount it → restate as value recovered or created, with a number.
- **Unsized why:** "this happens regularly" → no reason to prioritise it → size it from a real case and the frequency.
- **Everything in one goal:** pilot, expansion and platform work under one heading → milestones stretch for years → split into a sequence of goals.
- **Foundations on the slide:** data or platform work shown as its own goal → the business does not care → make it an enabling milestone or keep it off.
- **Milestone noise:** a dozen granular steps → readers stop caring → keep the few that show on track or at risk.
- **Risk register on the slide:** five rated risks with long mitigations → leadership cannot see what they must decide → keep the blocked item and the decision it needs; the full register stays in the tracker.
- **Busy timeline:** every milestone, dependency line and caveat on one slide → nothing stands out → one or two short lines per lane per quarter; the full lists stay on each goal's slide and dependencies go in the notes.

## Next steps
- `product-brief` once the goal and why are agreed
- `roadmap-planning` to sequence the goals that follow
- `epic-hypothesis` when the outcome needs a testable bet
