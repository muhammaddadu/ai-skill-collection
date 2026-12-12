---
name: workshop-facilitation
description: Facilitate workshop sessions in a one-step, multi-turn flow. Use when an interactive skill needs consistent pacing, options, and progress tracking.
metadata:
  intent: >-
    Provide the canonical facilitation pattern for interactive skills: one step at a time, with clear progress, adaptive recommendations at decision points, and predictable interruption handling.
  type: interactive
  theme: workshops-facilitation
  best_for:
    - "Adding structured facilitation to any PM workshop or guided session"
    - "Running interactive sessions with numbered recommendations and progress tracking"
    - "Ensuring your workshops stay on track and end with actionable choices"
  scenarios:
    - "I want to run a structured positioning workshop with my product team — set up the facilitation protocol"
    - "Help me facilitate a discovery sprint kickoff with clear questions, options, and progress labels"
  estimated_time: "varies by workshop"
---

## Facilitate the requested session

The host skill supplies the domain questions and owns the final artifact. Use this protocol for guided work.

1. Treat the request, attached notes, earlier answers and any invocation arguments as context already supplied. Skip answered questions. For a one-pass request, produce the result immediately and label assumptions and unresolved decisions.
2. Start a guided session with the first material question. Allow a context dump or best-guess draft without requiring a separate mode choice. Keep an honest progress label, such as “Choosing a segment” or “2 of 4” if the count is known.
3. Ask one question per turn. For decisions, lead with the recommended option and reason, then give distinct alternatives and their trade-offs. Accept numbered, combined or free-text answers. Avoid a duplicate “Other” option in clients with a free-text field.
4. Answer interruptions directly, keep the decisions already made and resume at the unresolved step. Pause when asked. An inferred answer never supplies sign-off or permission for an external action.
5. Finish with the requested output, key decisions and anything still needing validation. Feed the result to the host without repeating intake or creating a second artifact.
