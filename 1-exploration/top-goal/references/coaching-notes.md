# Coaching notes behind the Top Goal rules

These come from a CPO's coaching session while rewriting a product director's goals for a first QBR. They are the reasons behind the workflow; use them to explain a change, not just to make it.

## What a goal is
- A goal is the **what**: narrow, specific and prescriptive. "Be more prescriptive."
- It must be specific enough that if you and your manager were hit by a bus tomorrow and the team carried on, everybody would understand what success looks like. If it is too generic, nobody knows what was or wasn't done.
- Prefer narrow and specific so you can **declare victory and move on** to the next narrow thing. A large, amorphous goal has questionable value.
- Goals change as you deliver them: complete one, say so at the QBR, and the next QBR shows the next goal.
- It is less about the vision and more about tangible goals the business can understand and see completed. The current-state trap is goals that read as strategy or long-term vision.
- Broader foundational thinking is the product manager's job: think ahead about the wider value, but don't tell everybody about it.

## The why
- Don't repeat the goal in the why; it is already said.
- Frame it positively, as an opportunity: "recover transactions" rather than "prevent lost revenue". Value is additive, so people see and feel it.
- Prevention is invisible. Nobody cares about security until something bad happens; if you prevent bad things, nobody feels it. Warnings that "all this will happen if we don't" aren't believed ("I didn't feel anything, we kept going"), and people only react after an incident.
- When something can only be framed as risk, quantify what was kept, for example downtime avoided by a patch, rather than describing the threat.
- Ask "so what?" seven times. "The restaurant was unaware until the next day. So what? Lost transactions. So what? How many?" Keep digging: why does anyone care, invest in it, prioritise it?
- Use historical data as illustration: one known incident cost X; if it happens N times a quarter per site, extrapolated across every site, this is the size of the prize. Something that really hammers home the why.
- Use the market's own expected-impact numbers when they have them.

## Outcomes and milestones
- The outcome answers: how does this move the needle for the business, and how do I know what I built did anything of value? It makes the conversation black and white.
- Milestones show progress in pursuit of the what and the why; they are the steps to get there.
- If the work takes a year, don't show nothing, or "in progress" for nine months. Milestones must be short enough to show you're on track (to yourself too) but not so granular that people think "this doesn't affect me".
- One or two per quarter; one or two a month is fine too. Never more than the slide can take.
- Foundational work (data, platform) can be invisible, or a milestone in its own right when it enables the goal.
- A first activation can be a milestone: "activate in one market", then report what that market showed.
- Narrow the first goal to one market. Expanding to the next markets is the following goal at the following QBR.

## Why the discipline pays off
- You signal what you intend, then show you did exactly that. People react ("that's huge"), and next time they believe you because you delivered before. Credibility earns the next investment.
- "If you do nothing except recover X in revenue and generate Y from a new revenue lever, nobody cares about the rest." Lead with that.
- The goal + why + outcome structure is the step before a brief. Use it on any new or "hare-brained" request: what's the goal, why is it important, how will I know it succeeded?
- Repetition and a consistent slide structure train the rest of the business to think this way, without them noticing.
- Less is more.
- Data areas are the hardest to narrow because data could be anything; tie them to something the business cares about.
- Wrestle with it now: getting the goal and the language right up front makes execution and communication much easier. The first QBR won't be perfect; it gets better each time.

## From the CPO's edits to a draft deck
These are what the CPO changed when reviewing the deck, not what they said, so treat them as house style.
- Took the internal tool name out of a goal sentence: the shift leader gets an alert, without saying which app shows it.
- Wrote money as $19K and $7M, capital K and M.
- Swapped "those sales come back" for "those sales are reclaimed": value won back, said actively.
- Retitled a timeline so the product's brand name leads and the supporting work is shortened ("Acme Insights and the Data Foundation").
- Cut two risks slides from five rated risks with long notes to one row each: the item that is blocked, stated as its state ("compliance actions are blocked", "the regional version is blocked"), with the mitigation written as the decision needed from named leaders and the owner left as `[Name]`. Speaker notes were removed.
- The product director, in the same review, asked for a milestones timeline that was "too complex and busy" to be cut to one or two short lines per lane per quarter.

## Tracker hygiene
- Every item has a target date and a tag for its area.
- Every item names the goal it belongs to; milestones name their parent goal.
- The owner shows at the top of each goal.
- When an item is At Risk or Blocked, its comment shows with it.
