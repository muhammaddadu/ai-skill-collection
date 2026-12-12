---
name: source-deep-review
description: "Review a long deck, PDF or report end to end and return its story, inputs, methods, outcomes and gaps with page refs, plus a check of figures quoted from it. Use when asked to understand a source properly or verify our numbers against it. Do NOT use for a quick skim (pdf) or for challenging our own draft (critical-review)."
type: workflow
domain: utilities
---

# Source deep review

## Purpose
Read a whole source so nobody else has to, and hand back a summary that can replace it: the problem it
tackles, what went in, how the work was done, what came out, and what it leaves open. Every fact carries
its page, sheet or section so a reader can check it.

## Outputs
**Artifact:** a source review
**Format:** markdown, mostly tables
**Location:** returned in chat, or saved where the hosting project keeps research notes (never inside the source's folder)
**Audience:** the person who has to act on the source without reading it

## Prerequisites
- The file. For a PDF, extract the text first (`pdftotext -layout`, pages split by form feed) into a
  temporary folder.
- Optional: figures already quoted from the source (in a doc, slide or chat) to verify.
- Optional: the reader's question (for example, "what did this work need that it did not have?").

## Workflow
1. **Map it.** List every page with its first lines. Find the contents page or section dividers and name
   the sections. Note any drift between printed and file page numbers.
2. **Read the text, then look at the pictures.** Text extraction mangles charts and tables and drops
   blank cells. For every chart, table, waterfall or matrix page, view the page image (the Read tool's
   `pages` parameter, up to 20 pages per call) and report what it shows, blanks included.
3. **Delegate a long source.** Over about 60 pages, hand the read to a subagent with the output shape
   below, so the main conversation keeps only the summary. Tell it the file is read-only and confidential.
4. **Fill the output shape.** Page numbers on everything. Quote short phrases verbatim where the wording
   matters; paraphrase the rest.
5. **Verify quoted figures.** For each figure already in use: right, imprecise or wrong, with the page and
   the exact wording. Look for numbers that are conditional ("at a higher price"), scoped to a subset
   (only orders that add an item), or added late with no analysis behind them.
6. **Report what is empty.** Blank owner, timing or success columns; section dividers with nothing after
   them; content the contents page promised that never appears; one metric with two values. These are
   often the most useful findings.
7. **Answer the reader's question last**, in the source's own terms: what it needed or lacked, not what
   someone should build.

## Output shape
1. **The story:** the problem, the headline finding, and a table of sections with pages and the argument each makes.
2. **Inputs:** a table of every data source (detail, period, granularity, supplier, caveats), then the
   inconsistencies inside the source.
3. **Methodology:** each method in one or two lines.
4. **Outcomes:** findings, the full recommendation list, targets with units, and what the next-step or
   execution pages contain or leave blank.
5. **Item deep dive** (when one case matters): every page it appears on and what each says.
6. **Check of quoted figures:** figure, verdict, note.
7. **What happens after:** testing, measurement, follow-up and data refresh, as the source states them.
8. **Against the reader's question.**

## Pitfalls
- **Trusting the text layer:** charts become number soup and empty cells vanish → findings are wrong → look at the page image.
- **Rescoped numbers:** a figure true for a subset gets quoted for the whole → overclaims → state its scope.
- **Late additions:** a highlighted bullet with no analysis reads like a recommendation → say where it came from.
- **Summary bloat:** an essay does not replace the source → tables, page refs, short lines.
- **Leaking the source:** confidential material copied into notes or shared folders → keep extracts in a temporary folder and quote only what the reader needs.

## Next steps
- `critical-review` to challenge the source's conclusions
- `humanizer` before the summary goes to anyone else
