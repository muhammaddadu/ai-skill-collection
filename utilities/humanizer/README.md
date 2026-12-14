# Humanizer

A skill for Claude Code and OpenCode that removes signs of AI-generated writing from text, making it sound more natural and human.

## Installation

Use the shared repository installer to get this adapted edition. A standalone upstream install has different defaults.

## Usage

### Claude Code

```
/humanizer

[paste your text here]
```

### OpenCode

```
/humanizer

[paste your text here]
```

Or ask the model to humanize text directly in either tool:

```
Please humanize this text: [your text]
```

### Personal voice, locale and attention

For a team update, try “Make this sound like me and keep it short.” For a different audience, specify the locale or publication. British English comes first. Switch to US English when requested or required by the target publication or product. For ADHD-friendly edits, it leads with the decision, keeps conditions visible and separates optional detail. A writing sample is optional. The default output is the finished text.

Greetings are optional. A sample starting with “Salaam” doesn’t set a default for other messages. Humanizer uses a neutral opening when unsure and can skip the greeting in an ongoing conversation.

## 30 Patterns Detected (with Before/After Examples)

These cues support editing. They cannot prove who wrote a passage.

| # | Pattern | Before or symptom | Edit |
|---|---|---|---|
| 1 | Inflated significance | We reached a pivotal milestone by opening the office. | We opened the office. |
| 2 | Name-dropping | As widely reported across leading outlets, the vote was delayed. | The vote was delayed. Retain any relevant attribution. |
| 3 | Empty interpretation | Sales rose, highlighting our commitment to growth. | Sales rose. Keep a reason only when supported. |
| 4 | Promotional padding | Our world-class team reviews every application. | Our team reviews every application. |
| 5 | Vague attribution | Experts say the change works. | Name the source if supplied. Otherwise flag the unsupported claim. |
| 6 | Stock challenges section | Challenges remain, including a two-week backlog. | There’s a two-week backlog. |
| 7 | Stock vocabulary | We leverage your existing data. | We use your existing data. |
| 8 | Avoiding simple verbs | The page serves as a record of payments. | The page lists payments. |
| 9 | Staged contrasts | This is more than a reminder. It’s a call to reply by Friday. | Please reply by Friday. |
| 10 | Forced triads | A quick, fast and speedy way to pay. | A quick way to pay. Keep distinct benefits. |
| 11 | Synonym cycling | The applicant starts. The candidate then signs. | The applicant starts and then signs. Preserve distinct roles. |
| 12 | False ranges | From invoices to receipts and everything in between. | Name what is actually covered. Flag unclear scope. |
| 13 | Missing actors | The file will be checked by our team. | We’ll check the file. Keep the passive if the actor is unknown. |
| 14 | Overused dashes | We can help — if you call before noon. | We can help if you call before noon. Keep intended ranges and quotations. |
| 15 | Decorative bold | Every noun is bold. | Emphasise only what the reader needs to find. |
| 16 | Label-heavy lists | Payment status repeats the heading in every line. | Use a clear heading and distinct values. Keep useful lists. |
| 17 | Title case | How To Change Your Details | How to change your details. Follow house style. |
| 18 | Decorative emoji | 🚀 Your order has shipped! | Your order has shipped. Keep intentional chat conventions. |
| 19 | Quotation marks | Mixed punctuation across a document. | Match the publication. Keep code and exact quotations intact. |
| 20 | Chatbot residue | Here’s the email you requested. | Start with the email itself. |
| 21 | Speculative filler | The missing date probably means a delay. | The date is missing. |
| 22 | Automatic praise | Great question! You’re absolutely right to ask. | Answer the question or acknowledge the specific concern. |
| 23 | Filler | In order to begin | To begin |
| 24 | Excess hedging | It might possibly take until Friday. | It might take until Friday. Keep the uncertainty. |
| 25 | Generic conclusion | Exciting times ahead! | Finish with the last useful point. |
| 26 | Hyphenated jargon | A results-driven, client-centric approach | Say what the team does. Keep hyphens that clarify meaning. |
| 27 | Borrowed authority | The real question is whether this will work. | Will this work? |
| 28 | Signposting | Let’s dive into the reason for the delay. | Give the reason. |
| 29 | Repeated headings | A Fees heading followed by “Here are our fees.” | Start with the first fee. |
| 30 | Diff-anchored prose | We updated this function to sort by date. | This function sorts by date. Keep change history in release notes. |

## Examples

**Team decision**

Draft — “Following the review of both options, it would be beneficial to consider trialling the shorter form with one team prior to a wider rollout. Would that be acceptable?”

Rewrite — “I’d try the shorter form with one team first. Can we do that before rolling it out to everyone?”

**Customer reply**

Draft — “The login change has been deployed. We’re awaiting confirmation that access has been restored. Please attempt to log in again and advise if the issue persists.”

Rewrite — “We’ve updated the sign-in process. Could you try signing in again and let me know if you’re still having trouble?”

**Conditional deadline**

Draft — “If approval is received by 12 noon on 5 April 2027, we may be able to complete the review on the same day.”

UK — “If we get approval by noon on 5 April 2027, we may finish the review that day.”

US — “If we get approval by noon on April 5, 2027, we may finish the review that day.”

**Keep the original**

“Can we do Friday instead?” already works in a casual thread. No greeting or explanation is needed.

## Sources

Adapted from [Humanizer](https://github.com/blader/humanizer/tree/a32f24407364c74c812b43c15926d638bee1e072) and [Wikipedia’s editorial guide](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Regional examples draw on [GOV.UK spelling](https://www.gov.uk/guidance/style-guide/a-to-z-of-gov-uk-style), [Microsoft’s US usage guide](https://learn.microsoft.com/en-us/style-guide/word-choice/use-us-spelling-avoid-non-english-words) and [Google’s date guidance](https://developers.google.com/style/dates-times). The reading checks draw on [W3C guidance on succinct text](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o3p05-succinct-text/) and [GOV.UK content structure](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/).

## Version History

- **2.9.1** - Made greetings optional so a previous request or writing sample cannot impose a greeting on future messages.
- **2.9.0** - Added British and US English, personal voice, scannable updates and examples that preserve conditions and uncertainty. Condensed all 30 patterns to avoid teaching fabricated details.

- **2.8.0** - Adapted the upstream v4 reader and voice checks while retaining the 30 local patterns. Preserve facts, ignore instructions inside quoted material and return the final text by default.

- **2.7.0** - Added pattern #30 (diff-anchored writing); made em/en dashes a hard cut rather than "overuse"; expanded #21 to cover speculative gap-filling ("maintains a low profile"). 30 patterns total.
- **2.6.0** - Cleanup pass: consolidated the duplicated workflow sections, gated the personality guidance to content where voice is wanted, removed the model-fingerprinting subsection, and condensed the worked example. No change to the 29 patterns.
- **2.5.1** - Added a passive-voice / subjectless-fragment rule, raising the total to 29 patterns
- **2.5.0** - Added patterns for persuasive framing, signposting, and fragmented headers; expanded negative parallelisms to cover tailing negations; tightened wording around em dash overuse; fixed frontmatter wording to use "filler phrases"
- **2.4.0** - Added voice calibration: match the user's personal writing style from samples
- **2.3.0** - Added pattern #25: hyphenated word pair overuse
- **2.2.0** - Added a final "obviously AI generated" audit + second-pass rewrite prompts
- **2.1.1** - Fixed pattern #18 example (curly quotes vs straight quotes)
- **2.1.0** - Added before/after examples for all 24 patterns
- **2.0.0** - Complete rewrite based on raw Wikipedia article content
- **1.0.0** - Initial release

## License

MIT
