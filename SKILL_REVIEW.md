# Skills collection review — 2026-09-05

For the current two-skill portfolio read [upstream upgrades and two entry points](#upstream-upgrades-and-two-entry-points). The September and first December inventories below describe earlier revisions.

## Scope and evidence

Reviewed the inventory and discovery descriptions of all 140 repository skills,
scanned their entrypoints for repeated content and oversized bodies, and ran
repository-wide manifest, path, name, description, and YAML checks. Semantic
review focused on overlapping workflows and the instructions changed below.
No byte-identical entrypoints were found.

This is a collection and instruction review, not an execution test of every
domain workflow. External provider capabilities, platform benchmarks, and
vendored technical guidance were not comprehensively revalidated online.

## Improvements

| Area | Change |
|---|---|
| Shared facilitation | 25 consumers now load the canonical protocol rather than copying its rules; redundant interaction paragraphs removed |
| Discovery | Clarified direct synthesis versus workshops for positioning, journeys, and story maps |
| Web design | `image-to-code` reuses `imagegen-frontend-web` for art direction and owns extraction, implementation, and visual verification |
| Design presets | Clarified general UI versus specific material/motion styles; removed simulated Python execution claims and added reduced-motion handling |
| Brandkit | Moved optional logo methods, visual modes, and prompt template into routed references; entrypoint reduced from 802 to 496 lines |
| Image providers | `gpt-image` targets requested CLI/API execution or gallery consultation; ordinary Codex image work routes to built-in `imagegen` |
| Networking | Scoped the Expo client skill to React Native/Expo rather than every network operation |
| Full output | Scoped completeness guidance to explicit unabridged requests and allowed complete workspace artifacts |
| Ads | One audit owner and one scoring reference; added missing platform coverage, unverified-evidence handling, and explicit aggregate normalization |
| Authoring | Replaced obsolete commands and conflicting metadata guidance in the PM design reference |

All 140 invocation names and both manifest memberships are retained. Total
entrypoint lines decreased from 43,201 to 41,535. Some content moved into
references; the reduction is not a claim that all those lines were deleted.

## Deliberate boundaries

- Mobile image concepts retain platform, safe-area, navigation, and flow guidance.
- Accessibility/code audits retain a separate purpose from aesthetic design.
- Research collection and executive narrative synthesis remain distinct stages.
- Workflow and workshop skills keep their domain-specific questions and outputs.
- Legacy `design-taste-frontend-v1` remains available for explicit compatibility.
- Plugin-managed and separately installed skills were not rewritten by this repository pass.

## Validation and remaining limitations

- Repository lint passes for all 140 skills and both manifests.
- All 140 YAML frontmatters parse, and names match directories.
- Both installations resolve all 140 manifest entries to the intended repository directories.
- No broken top-level symlinks were found in the Codex, Claude, or agents skill roots.
- Rewritten schema-compatible skills pass the bundled Codex validator.
- The strict Codex validator rejects legacy top-level metadata in 114 skills;
  the other 26 pass. These existing fields include both descriptive metadata
  and runtime-facing fields such as invocation hints. They were retained to
  avoid silently changing cross-runtime behavior. Discovery/link checks do not
  prove every runtime interprets every legacy field identically.
- Several long vendor entrypoints remain. Further extraction should be guided
  by actual invocation behavior and preserve upstream provenance.

## Review scenarios

Checked instruction routing for a ready-to-write positioning statement versus
a guided workshop, a website-image request versus a working website request,
an Expo request versus server networking, and default Codex images versus an
explicit CLI request. These are instruction walkthroughs, not independent
end-to-end generation tests.

## UI portfolio review — 2026-12-09

The core UI design portfolio went from **14 installed skills to 7** in each client. Two lead work on actual pages. Choose by the task on that page. A quote landing page needs a reason to enquire. The form behind its CTA needs reliable input, validation and recovery. A redesign starts in the same skill as a new build for that surface.

| Requested output | Primary | Preserved or consolidated capability |
|---|---|---|
| Functional UI | `cleanui` | New or existing admin screens, forms, queues, review, analytics, editors and mobile interaction. Owns shared visual review and reusable field checks. |
| Marketing UI | `design-taste-frontend` | Public sites, portfolios, campaigns and conversion journeys. Contains the former v1, cinematic, industrial, minimalist and tactile directions as choices within the brief. |
| Mockup images | `ui-reference-images` | Replaces both imagegen frontend entries. Web sections and native screen flows have different references and output proportions. |
| Code from a selected visual | `image-to-code` | Preserves extraction, responsive translation, deviations and same-state visual comparison. Can consume supplied images directly. |
| Web accessibility and interaction findings | `web-design-guidelines` | Code audit and browser evidence, with Vercel's live rules. |
| Options from a catalog | `ui-design-system-search` | Retains the searchable data, CLI and optional project-level design-system output. Narrow requests now run a targeted search. |
| Documentation of an existing design system | `stitch-design-taste` | Produces a source-grounded Stitch DESIGN.md. Observed tokens win over the old aesthetic defaults. |

The [migration map](retired/ui-skills.tsv) lists every retired name. Public-site uses of the former redesign skill go to the marketing workflow. A requested industrial or minimalist **admin** tool still starts with product UI and uses only the relevant treatment. Exact former instructions and provenance remain in repository history at `8a9788a`.

**Adjacent skills reviewed.** Brand creation, brand boards and identity extraction (`brand-creation-studio`, `brandkit`, `ads-dna`) produce identity artifacts. `ads-landing` diagnoses a paid campaign's landing experience. `design-signal` records confidence and open design decisions. `building-native-ui` owns Expo Router screens, `expo-native-platform-ui` owns native control APIs, and `react-native-skills` and `react-best-practices` address implementation performance. Tailwind fundamentals, shadcn setup and Expo styling each solve a different stack problem. Electron packaging, standalone image generation, screenshot capture, storyboards, E2E automation and full-output instructions also have distinct deliverables. These stay independently available.

### Upstream evidence and adoption

Reviewed the following primary sources at pinned revisions. The comparison was by trigger, output and how a defect would be caught. It was a workflow comparison, without a visual-quality or conversion benchmark.

| Source inspected | Decision in this collection |
|---|---|
| [Impeccable 4.13.1](https://github.com/pbakaus/impeccable/tree/446a8aa66ce04ca9cfc5290c8b6352507cb57942/plugin/skills/impeccable) | Its separation of persuasion from task execution fits mixed products. Adopted surface-specific criteria and familiar controls in operational screens. Existing projects keep their own design context. |
| [Taste Skill 2.5.1](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill) | Adopted subject-specific imagery, one coherent visual system and browser inspection of real pages. Fixed screen heights, required entrance effects and blanket hooks conflict with some existing brands and short tasks. |
| [Anthropic frontend-design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) | Ground art direction in the subject and give structural elements a reason to exist. Folded into marketing direction and subtraction. |
| [Emil Kowalski's design engineering skills](https://github.com/emilkowalski/skills/tree/fba220cc17cf5699e925e6b7eac006c36eed0d00/skills) | Adopted adversarial content and interrupted transitions as test inputs. The agent can reverse a drawer halfway through opening and check both focus and final state. |
| [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) | Retained the live upstream rule source and file-level findings. The local workflow adds reproduction in context. |
| [Google Stitch design-md](https://github.com/google-labs-code/stitch-skills/tree/7a82e1be1659aa5c1f3d99fdb5b4b34f4664e71a/plugins/stitch-utilities/skills/design-md) | Adopted extraction from screen assets and source values with clear provenance for estimates. Kept the reusable DESIGN.md deliverable. |
| [Expo's current UI skills](https://github.com/expo/skills/tree/d7589dd9875ad491421babcd1cc530a330cee9d4/plugins/expo/skills) | Distinguish Router/navigation from native controls. Updated the SDK selection guidance alongside existing SDK 55 examples. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/9ea32acb021f2a8cc1389cc941f9219c75d16e8e/src/ui-ux-pro-max) | Its searchable catalogs serve an explicit lookup job. Kept the local CLI and data. Treat the results as candidates to evaluate against the project's tokens and content. |
| GOV.UK [error summary](https://design-system.service.gov.uk/components/error-summary/) and [check answers](https://design-system.service.gov.uk/patterns/check-answers/) | Adopted linked field-level recovery and contextual editing for multi-step forms. |

### How project lessons survive

The review scanned 39 available project learning logs for UI-related evidence and followed relevant entries, brand guidance, release feedback and the collection's own history. The working rules are reachable from the skills themselves. Private records and project-specific branding stay with their projects.

| Evidence reviewed | Reusable behavior | Where it lives |
|---|---|---|
| BI build and analytics dashboards | Trace plots to measured fields, handle zero versus missing, keep a distinct data palette, size components in their actual host, verify drill-down and filter persistence. | [Product workflow](3-delivery/cleanui/SKILL.md), [field checks](3-delivery/cleanui/references/project-lessons.md) |
| Onboarding, staff review and interactive reporting | Exercise the real keyboard and nested-dialog path, verify corrections and retry, compare like-for-like prototype states and measure completion quality alongside elapsed time. | [Functional flows](3-delivery/cleanui/references/task-flows.md), [shared review](3-delivery/cleanui/references/visual-refinement.md) |
| CRM component sheets, email previews and printed guides | Test the embedded document, actual hit targets, narrow widths and print layout. Use realistic inputs and verify all expected cases ran. | [Field checks](3-delivery/cleanui/references/project-lessons.md) |
| Portfolio reversions, agency brand rollout, lead-generation sites and hero films | Preserve recognizable identity and original assets, check crops and static posters, verify navigation and lead context across the CTA. | [Marketing workflow](3-delivery/design-taste-frontend/SKILL.md), [media and motion](3-delivery/design-taste-frontend/references/art-direction.md), [visitor decisions](3-delivery/design-taste-frontend/references/visitor-decisions.md) |
| Fundraising, property reports, native interactions and a note editor | Stress long content, keep actionable targets and report flags visible, offer alternatives to gestures, diagnose the actual source of scroll jank. | [Functional flows](3-delivery/cleanui/references/task-flows.md), [field checks](3-delivery/cleanui/references/project-lessons.md) |

**Alternatives considered.** Editing descriptions alone would preserve eight competing entry points. Adopting a whole upstream pack would add its own actions and assumptions to every project. A single combined marketing and admin skill would save one more name at the cost of a decision on every invocation. The two primary workflows keep those criteria visible at selection time. Specialists enter when the requested output changes.

### Routing checks

A local, tool-free Qwen3-family classifier selected one skill for each prompt at temperature zero. Given only the names and discovery descriptions, it selected an appropriate primary on **5/10** cases with the original 14 candidates and **8/10** with the revised seven. The old catalog received credit for a valid legacy specialist. The prompts included an admin queue, keyboard-obscured onboarding, a service landing page, a cinematic portfolio, two mockup requests, reference implementation, a code audit, a catalog lookup and design-system extraction. The two misses with the revised descriptions alone were the cinematic build and palette lookup.

With the installed routing instructions and seven adjacent skills added to the candidate set, the model selected the expected skill on **9/14 fresh requests**. It chose correctly for both marketing builds and both functional product changes. It also selected the intended palette lookup, native screen mockups, Expo Router, brand board and paid landing-page audit. It missed reference-to-code, a modal accessibility audit, DESIGN.md extraction, a homepage image and an Expo native picker. The README routing table gives the explicit owners for each. A small local classifier measures ambiguity under this setup. Claude and Codex session selection, design quality and business outcomes require their own evidence.

### Upstream upgrades and two entry points

On 9 December 2026 we checked upstream source history against the original imports. The current core UI catalog has **two discoverable skills**. Choose `design-taste-frontend` for a public marketing surface and `cleanui` for a functional product surface. Both open the same procedures for mockup images, implementing a selected reference, auditing accessibility, looking up design options and writing a DESIGN.md. A standalone lookup or audit defaults to `cleanui`. The five procedures have no independent skill manifests.

| Source and version evidence | What changed in the maintained skills |
|---|---|
| [CleanUI upstream](https://github.com/peterhdd/cleanui/blob/4b658aa0a6872b5b4b8a3e8efb571a24f70ebc20/SKILL.md) | Its current entry point and the file in our July import (`e033d09:design/cleanui/SKILL.md`) have identical bytes. Our product workflow has since gained checks for measured data, filter persistence, software keyboards, reference fidelity and recovery. |
| [Taste Skill history since our import](https://github.com/Leonxlnx/taste-skill/compare/e988add20dab0fa97d7a76781c48961c8184288e...952435f63acece7d2fcb4b4d3c1786c1c43603e0) | GitHub reports 184 repository commits ahead. We adopted the newer package-free [copy checker](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/scripts/copy-lint.mjs) inside the marketing workflow. Its findings remain editorial suggestions subject to approved copy and brand requirements. |
| [Vercel guidelines wrapper v1.1.0](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/web-design-guidelines/SKILL.md) | The repository was 48 commits ahead of our June wrapper pin. The relevant change is a bundled rule snapshot. Our accessibility procedure now works offline with the same SHA-256 as upstream and retains in-context reproduction for keyboards, focus and nested surfaces. |
| [UI UX Pro Max native dataset](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/9ea32acb021f2a8cc1389cc941f9219c75d16e8e/src/ui-ux-pro-max/data/app-interface.csv) | The local July catalog had web guidance. The newer upstream maps its web query to a native-oriented file. We added that file as a separate native search domain, preserving existing web results. The original import lacks an upstream revision pin. |
| [Interface Design](https://github.com/Dammyjay93/interface-design/blob/2f9be3206855bcb2d1d0af262c8bae25cba6658d/.claude/skills/interface-design/SKILL.md) and [official shadcn skill](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/skills/shadcn/SKILL.md) | For a staff queue, adopted the first skill's attention to the person's preceding task, decision and next action. For a shadcn build, adopted the official skill's inspection of the installed primitive base, aliases and existing components. Neither comparison warrants another general UI entry point. |

**Checks.** On two synthetic service pages, the copy checker flagged generic phrases on the first and returned zero findings on the concrete rewrite. A native icon-button query returned accessibility label guidance; the original web query still read the web catalog. The bundled audit file matches Vercel's published digest. The project lesson documents remain active references for both entry points. These checks establish specific capabilities; relative visual quality and conversion lift remain unmeasured.

**Routing retest.** On the same 14 prompt texts used for the preceding expanded-catalog test, the local classifier chose the intended entry point 13 times, compared with 9 previously. The acceptable owners changed because five outputs now share hosts. The candidate set included seven adjacent specialist skills in both runs. The remaining miss was a request to implement a React desktop comp, routed to React Native performance. This checks top-level selection only. The installer tests separately resolve all five procedures from both installed entry points.
