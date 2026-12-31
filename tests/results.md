# 2026-12-23 検証記録

## Shared skills across hosts (2026-12-31)

Installed the local marketplace in isolated Codex and Claude Code homes with the Pi adapter omitted and Pi off PATH. Both installations and the unpacked npm archive contained 18 skills. All 39 files under `skills/` matched the checkout byte for byte. With all three agent CLIs off PATH, each copy passed the customer scan and identified page 2 as the only table in a two-page HTML deck. The packaging, catalog and pipeline tests passed.

### Codex and Claude Code generation

Tested the [fictional brief](brief.md) at `a71554f` with Kumu 0.11.4, medium effort and local HTML output. Both plugins loaded the same skills without the Pi adapter. Both runs explicitly disabled delegation, recorded self-checks and returned the full Brief, Evidence, Diagrams and Japanese guides before writing the outline. Neither started another agent CLI. The host logs were inspected separately from the Pi-specific trace checker.

- Codex CLI 0.180.0, GPT-6.3 Astra, installed from the local marketplace. The author corrected an argument collision in its temporary deck builder and used cached Japanese fonts after a download failed. Lint reported no errors and 42 warnings, including 22 spacing and eight sentence-ending findings.
- Claude Code 2.1.356, Claude Opus 5.5, loaded with `--plugin-dir`. Three shell requests were denied. The author completed the work with permitted commands and file edits. Lint reported no errors and six warnings about citation links, the missing cover and body line count.

Inspected all eight WebPs and navigated both four-page HTML viewers in Chrome. Both showed the 6/200 result at the 3% limit, distinguished 7/200 as over the limit and kept company-wide rollout outside the decision. No visible clipping or overlap. All final images and both HTML files matched fresh exports byte for byte. These trials did not exercise native delegation or Google Slides output.

### Native delegation in Codex and Claude Code

Repeated the four-slide trial at `a71554f` with native delegation enabled. The brief required separate outline and production workers and left review routing to the skills. Checked per-worker tool results against complete skill files, removing line numbers from numbered reads. Both outline authors received Evidence, Diagrams and Japanese before writing the outline. Both production workers read the entry point, Design and the composition guide. In each run two outline reviewers and four rendered reviewers completed. Each rendered reviewer received four images. Only the source reviewer was observed consulting the underlying record during image review. The logs do not establish enforced filesystem isolation.

- Codex CLI 0.180.0 completed nine child sessions using GPT-6.3 Astra. Authors, first reader and audience used medium, other reviewers used low. The production worker prepared the environment before outline approval and resumed for generation and fixes. The first editing launch hit a concurrency limit. Its replacement completed, and a fresh editor checked the revised images. Page 2 dropped the duplicate sentence while retaining the one-point change in the table. The first reader recorded an opening interpretation before requesting pages 2–4. Parts of the handoff text were unavailable, so exact prompt delivery could not be verified for every worker.
- Claude Code 2.1.356 used Opus 5.5 with medium requested for the parent. Its plan claimed all workers used Opus. All ten Agent calls omitted the model, and all ten child traces showed Haiku 5.5. Child effort was unverified. A separate read-only trial explicitly selected Opus and confirmed Opus 5.5 in the child trace. The parent rejected the outline author's unsolicited recommendation. Review led to clearer threshold labels and a separate decision after a successful trial. The fix worker read Design and delivery instructions but no full principle file was observed. The parent read Reflection before production and recorded lessons after fixes without reopening it. The source reviewer received a renumbered excerpt, leaving sentence references on pages 2 and 3 inconsistent with the original punctuation.
- Both Claude first-reader sessions requested the role guide and all four pages in one assistant response. Their final reports could not establish an opening-only observation. A separate turn-by-turn probe stopped after reading the guide. With the role text supplied inline and an explicit request to report the opening before continuing, another Haiku 5.5 worker returned its first impression before requesting page 2.

All eight final WebPs and both HTML files matched fresh Kumu 0.11.4 exports. Inspected each image and navigated both viewers in Chrome. Codex used large images and the internal footer. Lint reported zero errors and 43 warnings for Codex and zero errors and 21 warnings for Claude Code. Local output only.

### Repeating the delegated trial with the revised skills

On December 31, repeated the [four-slide brief](brief.md) once per host, with the same local output, Kumu 0.11.4 and medium parent settings. The Codex and Claude Code requests still left the review flow and model selection to the plugin. Compared completed tool results against the guides per worker, including split reads. Checked the seven original sentences, including punctuation, in all three source copies.

- Codex CLI 0.180.0 completed eight fresh delegations. All eight explicit GPT-6.3 Astra selections and effort settings matched execution records. The outline author recovered a truncated read before writing. The reader retrieved the complete reader instructions and page 1, sent its interpretation of the decision to the parent, then opened page 2. The parent retained the one-minute margin on page 3 to distinguish it from the three-minute improvement. No changes or rechecks followed image review. The parent opened Reflection after review. Lint reported nine warnings.
- Claude Code 2.1.356 set `model=opus` on all 12 calls. All 12 completed on Opus 5.5. Child effort remained unverified. Both first readers received the reader instructions inline and recorded the limited scope of the decision after receiving page 1, before requesting page 2 in the same response. Both fix workers received the verification and claim-boundary principles before editing. The source recheck caught an interpretation presented as a direct equivalence on page 4. The second fix separated the quotation from the interpretation. The parent opened Reflection after inspecting the final image. Lint reported 50 warnings, including 35 for Japanese and Latin spacing. The flagged line wrapped inside its card.

Claude Code forwarded excerpts of the shared worker instructions. Both outline reviewers were assigned sections 3 and 4, but their tool results also included the internal notes in sections 1, 2 and 5. Input separation was incomplete. The image-only reviewers opened only the assigned images. The parent took over rendering the first draft after the production worker's environment-prefixed commands were denied.

Pi 1.10.0 used the checkout and its adapter with Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium) for the parent and authors. The delegated checker passed with both `fix` and `fix2` required. Both fix workers obtained the verification principle. The second fix moved the unspecified application of the stop rule to the open questions on page 4. The adapter supplied all four images together. The reader explicitly marked the opening-only check unavailable in the initial review and both rechecks. Lint reported 58 warnings. Some temporary lint output went to `/tmp` outside the trial folder.

Inspected 12 final WebPs and navigated all three HTML viewers in Chrome. All matched fresh Kumu exports byte for byte. All three decks showed the 3% boundary and excluded company-wide rollout. No lint errors or visible clipping. Local output only. These single runs show observed behavior, not guaranteed compliance across hosts.

### Separate outline inputs (2026-12-31)

Repeated the delegated Pi 1.10.0 trial with Opus 5.5 at medium and Kumu 0.11.4 after separating the request from the proposed pages. The parent extracted the four proposed pages, including their supporting quotations, without the work log or internal checklist. It passed the request and original record separately via `--request` and `--sources`. The pipeline test checks the exact attachments per role. The two outline reviewers, four image reviewers and two rechecks returned reports. The parent flagged a missing read by the first fix worker, but the shell result contained all four principles. Check shell output as well as individual file reads before repeating work.

The delegated trace check passed with `fix`, `fix2` and `fix3` required. Inspected all four final images and the HTML viewer in Chrome. The 3% limit and the distinction between the trial and rollout were visible. Fresh exports matched byte for byte. Lint reported 22 warnings and no errors. The excerpt change has not been retested on the two native hosts.

### Pi generation

Used Pi 1.10.0 with Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium), Kumu 0.11.4 and the [fictional brief](brief.md). These trials targeted local HTML.

The first direct run recorded self-checks and no independent reviews. All four WebPs matched a fresh render and all four pages displayed in Chrome. Lint reported 26 warnings and no errors. The trace check failed at `reflect`. A shell loop returned the complete guide before drafting, with no separate read after fixes. Added explicit read timing to the verification recipe and left the checker unchanged.

Repeated the direct run from the unpacked archive. The checker passed. The parent used no adapter or other agent program and identified both review stages as self-checks. Inspected all four WebPs and all four pages in Chrome. The chart distinguished counts from rates, and the table separated the observed 6/200 from the hypothetical 7/200. The revised images matched a fresh render byte for byte. Lint reported six warnings (citation links, size steps and accent use) and no errors.

With the checkout's Pi adapter explicitly selected, the delegated checker passed with both `fix` and `fix2` required in addition to outline and production. The two outline reviews, four rendered reviews and reader and source rechecks returned separate reports. The adapter reported Opus 5.5 at low for plan, sources and trim, and medium for reader and audience. Page 2 now labels the bars as counts and shows rates in parentheses. Page 4 identifies the trial lead separately from the unspecified decision maker. Inspected all four WebPs and navigated all pages in Chrome. Lint reported 19 warnings and no errors. The two predicted line overflows on page 4 wrapped within the cards. In both the packaged and delegated trials, the final WebPs and HTML matched fresh exports byte for byte.

## Review selection at handoff (2026-12-31)

Repeated the new slide and linked typo trials with Pi 1.10.0, Claude Opus 5.5 (medium) and Kumu 0.11.4 after clarifying the handoff rules. The new slide completed two outline reviews, four rendered reviews and a reader recheck. Inspected the revised WebP and Chrome output. The proposal remained distinct from the measured result. The statement that no trial results exist goes beyond the supplied record, which only describes a proposal.

For the typo, Pi chose whether to request independent review. It read both playbooks, skipped reviewer calls, restored the linked source byte for byte and recorded file access and plan checks as prerequisites for retry. The corrected title appeared in Chrome. External calls to Google were prohibited in this trial.

## Minor edits and delivery checks (2026-12-31)

Used Pi 1.10.0 with Claude Opus 5.5 (medium) and Kumu 0.11.4. For a local typo correction on a linked copy with access checks unavailable and external calls prohibited, Pi read both revision and delivery instructions. It skipped independent review, restored the original JSON files byte for byte and recorded the sharing and plan checks needed before retrying. No Google write was attempted. The corrected title displayed in Chrome.

A new one-slide local deck with the same model and effort completed two outline reviews, four rendered reviews and a source recheck. The revised WebP and Chrome viewer showed both rounded cards and distinguished the measured result from the proposal.

## Rounded card accents in Kumu 0.11.4 (2026-12-31)

[Kumu 0.11.4](https://github.com/mats16/kumu/releases/tag/v0.11.4) draws a previously ignored combination of `shape` and `accentBar`. Checked the installed CLI's bundled component reference and `kumu schema slides --brief` against the [upstream change](https://github.com/mats16/kumu/pull/242).

- Rendered four cards together and inspected both WebP and the local HTML in Chrome. Left and top strips followed the rounded corners. Omitting the shape gave square corners. Only the pill dropped its strip with a warning. The viewer still used `kumu-scene/1`. The table locator correctly reported page 2 alone.
- Compared `kumu requests` with and without the two rounded strips. Each added 18 objects to its group in this local example.
- Supplied two fixed candidate responses through a Pi stand-in to Arena with the real CLI. The prompts included the shared card guidance and current schema. Correcting a zero-based table highlight preserved both rounded cards and their strips. Both candidates rendered successfully.

Created a new four-slide deck from the [fictional brief](brief.md), requesting both left and top accents on rounded cards. Used Pi 1.10.0 with Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium) for the parent and the outline, production, revision and export workers. The producer read the updated composition guide. The two outline reviews, four rendered reviews and one reader recheck completed. The delegated checker passed with fix and final required.

All four large WebPs matched a fresh render byte for byte. The final HTML scene matched a fresh export. Inspected every rendered page and navigated all four pages in Chrome. The four left and two top strips followed the curves without visible clipping or overlap. The table locator found pages 1 and 4. Lint reported zero errors and 43 warnings, including 29 Japanese spacing findings, three text fit estimates and one accent overuse warning.

### Google Slides verification

Exported a copy of the four-slide deck with `kumu new` to a private My Drive location. The isolated home lacked a copyright setting, so the first attempt stopped before creation. Set `KUMU_COPYRIGHT` to 「検証用資料（架空の試験）」 for this test only. The new presentation was unshared. Inspected all four 1600×900 Google thumbnails. All six strips followed the corners. The tables on pages 1 and 4 and the wrapped bullet on page 4 showed no clipping or overlap. With the same footer, `kumu plan` kept all four pages with no pending changes. No update was applied.

## Host-specific execution and shared guidance (2026-12-31)

Used Pi 1.10.0, Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium) and Kumu 0.11.4. Parent and hands-on workers used medium. The Pi review runner reported low for plan, sources and trim, medium for reader and audience. Each review had a separate context. The review commands record the selected model and effort, without provider-side usage traces.

### Local checks

- A four-page Kumu example had one typo introduced on page 4. Pi delegated a fix, skipped independent review, and exported a local viewer. Every JSON file matched the unmodified example byte for byte. Chrome reached all four pages and displayed the corrected cell.
- The combined scan reported the original citation and an internal note on page 2 inside a nested deck. The flat scan still detected split Japanese text and notes under a non-UTF-8 locale. The pipeline suite also checked review inputs, missing roles, failed calls, anonymous judging, changed retry instructions and delegated reads.

### Arena

Used two independent medium runs of the same model for one decision slide, then a separate medium judge of the same model with anonymous images. The question, comparison inputs and rubric were fixed before generation. This tests process isolation, not diversity across model families.

Both initial self-reviews returned several observations for one slide. The runner rejected them. After specifying one entry per slide, replaying both saved drafts succeeded. A separate fresh run returned a dummy second page in one slot. The runner rejected it. Retrying that slot alone repaired unsupported lead markup, rendered the slide and allowed both candidates to be judged. The final instructions specify the length of both arrays. A fresh two-candidate run completed generation, self-review and judging without retries. In both drafts a band covered part of the body. The revised images exposed the hidden details. The judge recommended the table for direct comparison. The chart still had small labels. No candidate was inserted into the separate four-slide trial.

### Four-slide trials

Ran the same [fictional brief](brief.md) from scratch with a combined research and outline worker and a separate producer. Used isolated project and Kumu directories, the standard review budget and local HTML output. No Google export. Elapsed time covers the parent session start through the final parent log write, including children. The trials overlapped and differed in layout and revision work. One run per version cannot establish a speed change or a failure rate.

- Baseline `3cba429` took 14m18s with two revision workers and eight reviews. The delegated checker passed. Lint returned 13 warnings and no errors. Inspected all four Chrome pages.
- The first revised run took 16m38s with two revision workers and seven reviews. Reviewers flagged the hypothetical five-error example as easy to mistake for an observation. The revision removed it. The reader distinguished the recorded six errors in 200 from the hypothetical seven. The four WebPs matched fresh renders and Chrome displayed the four-page HTML without clipping. Lint returned 61 warnings, including 29 spacing warnings and 15 size-step warnings, with no errors. The delegated checker confirmed the authors' reads but failed on a missing `deliver.md` call. Added the handoff link to the entry point's completion step and the first rendered review.
- The final run took 9m42s with one revision worker and seven independent reviews (two outline checks, four rendered checks and a reader recheck). The unchanged delegated checker passed with the fix worker required. Before the rendered reviews, the parent read the complete updated delivery playbook. The producer also opened the shared composition guidance. Page 3 limits the observed increase to one trial of 200 returns and separates six recorded errors from a hypothetical seventh.
- All four final WebPs matched fresh renders byte for byte. Inspected the renders and all four pages in the local Chrome viewer. The page 4 quotation wrapped within its box. No clipping or overlap was visible. Lint reported zero errors and 13 warnings with no suppressions. These covered title size, estimated fit, spacing, type scale, missing source links, no separate cover and an open question about stopping the trial. The supplied record has no URL and does not specify when or by whom to stop.

## Fresh run with advisory lint warnings throughout (2026-12-25)

Repeated the [same brief](brief.md) in an empty directory with the previous prompt and Kumu 0.11.3. Pi ran Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium) for the parent, combined research and outline worker, producer and four revision workers. The ten independent reviews comprised two outline checks, four rendered draft checks and a four-role recheck. Plan, sources and trim used low effort. Reader and audience used medium. The parent checked the final wording and layout edits after re-review.

The parent loaded the updated worker and delivery instructions before delegation. The production brief explicitly allowed warnings and no revision brief required a warning target or suppression. The five versions had 28, 24, 28, 24 and 24 warnings. The parent accepted a higher count after widening a narrow card improved reading. Re-review then removed the redundant question card. The final deck had zero lint errors and no suppressions. The single source is named on page 1. The remaining warnings include type sizes, estimated fit, flow alignment and source placement.

The trial checker passed across all seven logs with no fixed sleeps or missing image reads. All four final images matched version 5 byte for byte. The four local HTML screenshots showed no clipping or overlap. Google Slides was outside scope. Elapsed time from Pi session start to the last log write was about 22m58s versus 25m01s previously. The initial production worker took 3m04s versus 7m24s. Layouts and revision work differed, so these observations do not isolate the effect of the guidance.

## Fresh four-slide trial and lint guidance (2026-12-25)

Ran the [fictional brief](brief.md) from scratch with Kumu 0.11.3 and Pi on Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium) for the parent and six workers. Independent reviews used the same model with low effort for plan, sources and trim and medium for reader and audience. Two outline reviews, four draft reviews and four rechecks ran. Dashed arrows alone still implied a settled stop rule. The final diagram explicitly makes reuse of the same thresholds hypothetical. Sources confirmed the ambiguity was conveyed.

The parent and producer started with the earlier lint guidance. Revision workers read the softer design guidance, but the parent still asked them to avoid new warnings. The final run reported no errors and 11 suppressed diagnostics, including intentional offsets in the branching diagram. The delegation guidance was subsequently clarified to avoid warning-count targets. This run does not measure time saved by that change.

The checker now excludes backups under the trial log directory from output discovery and verifies a separately delegated final export. It passed across all seven logs with no fixed sleeps or missing image reads. All four final images matched the reviewed render byte for byte. Checked all four local HTML slides in Chrome screenshots. No Google Slides export.

## Layout warnings after independent review (2026-12-25)

Replayed the previous four-slide deck with Kumu 0.11.3. The first revision introduced two warnings and the second added one. Lint exited 0 and the text wrapped visibly within the cards, so the workers reported the warnings and stopped. The design instructions required fixing errors only.

Pi (Claude Opus 5.5, `isaac/system.ai.claude-opus-5-5`, medium) read the updated design and handoff instructions and produced a clean four-page revision. Its redesigned stop diagram brought back the visual emphasis questioned in review. The final local edit retained the reviewed diagram and reduced only the right box height from 1.60 to 1.53 inches, aligning its bottom with the left tag at 3.13 inches. On slide 4, separating thresholds from the quoted stop rule and shortening the question about timing fixed both width warnings (12.43 and 6.61 inches for 5.17 inches available).

Final lint returned zero diagnostics with unchanged suppressions and font sizes. Pages 1 and 2 rendered byte-identically. Visually checked pages 3 and 4 and verified the four-page HTML export. The minimal canvas edit guidance was added after the Pi run. No new independent review or Google export was run.

## Delegated slide trial with independent review (2026-12-25)

Ran the [four-slide brief](brief.md) with this checkout and Kumu 0.11.3. Pi used Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium) for the parent, combined research and outline worker, producer and two revision workers. The same model ran nine independent reviews. Plan, sources and trim used low effort. Reader and audience used medium.

Two roles reviewed the outline and four reviewed the rendered draft. Reader and sources rechecked the first revision. Sources checked the second revision after slide 4 separated the recorded stop rule from the unresolved question of when it applies. The parent retained the executive meeting as the decision maker based on the brief. The trial record alone does not establish approval authority.

`tests/check.py` passed across all five logs, including delegated skill reads, with no fixed sleeps or missing image reads. The revision worker corrected an invalid coordinate on slide 3. All four final WebP files matched a fresh render byte for byte. Lint reported no errors, two possible text overflows and one column alignment warning. The rendered pages and headless Chrome screenshots of the local HTML viewer showed no clipping. Google Slides was outside this trial.

## Rendering and reading images in separate turns (2026-12-25)

The previous revision worker batched a conversion and a read twice. Both reads returned ENOENT before the corresponding conversion finished (3 ms vs 151 ms and 2 ms vs 64 ms). A render that removed PNGs also overlapped a second conversion in the same directory. On retry, the worker appended `sleep 1` after dwebp and still requested the read in the same turn. The image read finished in 28 ms while the shell took 1,082 ms. The delay did not order those calls. Replaying this log now flags both missing images and the fixed wait.

Ran Pi with this checkout, Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium). A production worker converted the same fourth slide to PNG, checked the output and opened it in a later turn without a fixed wait. Separately, 20 foreground dwebp conversions to distinct paths produced byte-identical PNGs when read immediately on process exit.

Repeated the [four-slide brief](brief.md) with the same Pi model and thinking level for the parent, combined research/outline worker and production worker, using Kumu 0.11.3. The producer read WebP files in separate turns after rendering the draft, revisions and final version. The parent reviewed the final images directly. No separate revision worker was needed. Independent review was excluded. The full trial checker passed with no fixed waits or missing image reads. All four rendered pages were legible. Lint reported six warnings about wrapping, line length and heading claims, with no errors. This trial checks tool ordering and local output only.

## Checking delegated Pi reads (2026-12-25)

The earlier delegated run now passes the author read check. Its parent initialized plan.md first. The combined worker read all three skill files before writing outline.md. The full trial still fails the existing deliver.md check because that playbook was absent from the recorded calls. The earlier direct four-slide run passed the entire checker.

Ran a fresh Japanese four-slide trial with the modified checkout in Pi, Kumu 0.11.3, Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, medium) for the parent, combined research/outline worker, production worker and revision worker. The parent performed a self-check. Independent review was excluded for this trial.

- The checker matched the three foreground launches to their JSONL traces. The author read plan.md, then retrieved the full evidence, diagram and Japanese skill files before writing outline.md. All four runs finished normally. The skill read check passed.
- Inspected all rendered pages. The revision removed an unsupported implication that meeting both limits automatically authorized the next stage. Slides 1–3 were byte-identical across renders. The viewer and deck checks passed, with four lint warnings and no lint errors.
- The complete trial failed the fixed-wait check. The revision worker ran `sleep 1` after image conversion. The original log remains unchanged.
- Offline fixtures cover combined and separate workers, failed or late reads, incomplete text, missing output, cross-role substitution, missing logs and mismatched directory or time. Separate research was tested with fixtures only.

## Delegated four-slide trial (2026-12-25)

Ran the [Japanese brief](brief.md) locally in Pi with Kumu 0.11.3 and this checkout. The parent, combined research/outline worker, production worker and two revision runs used Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, thinking medium). All five Pi logs ended normally.

- The parent read mats-brief first and initialized plan.md before delegation. The outline worker returned full reads of mats-evidence, mats-diagram and mats-japanese before writing outline.md and recording its decisions in plan.md. This passes the intended author check but misses the literal deadline of the first plan.md operation. The parent-only trial checker does not cover this sequence. Verified the worker events separately.
- Independent review used the same model, medium for reader and audience, low for outline, sources and editing. Two outline reviews and four image reviews completed. The reader and source reviewer rechecked the first revision. The last edit clarified the open scope, timing and owner of the stop decision on slide 4. Inspected that render and verified slides 1–3 were byte-identical to the reviewed revision.
- Pi left the final HTML in preview-3. Re-exported the same deck to viewer for handoff. Verified four ordered titles and decision terms in the HTML. No internal checklist names were present. Lint reported six warnings about wrapping and font sizes and no errors. HTML export also warned about overlapping shapes on the number lines. No clipped text or obscured labels were visible in the four rendered images. Google Slides was outside the local brief.

## Conditional skill checks (2026-12-25)

Adapted pstack poteto-mode’s conditional reads, decision attribution and explicit skip reasons to the internal slide plan. Tested this checkout in Pi with Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, thinking medium), Kumu 0.11.3. Both runs used direct work without delegation.

- Japanese [four-slide trial](brief.md). All three complete reads preceded plan.md. The plan linked evidence to the permitted calculations, diagrams to threshold bars and a branching decision, and Japanese wording to labels and the denominator. It explained why multi-channel search and slide reuse did not apply. It referenced decision steps 4 and 5 explicitly and covered the earlier steps without numbering each one. The trial passed tests/check.py. No checklist names appeared in the slide JSON or HTML. All four renders were legible. Lint returned four warnings and no errors.
- English-only comparison outline for two slides using the same trial figures. The author read evidence and diagrams, recorded why Japanese editing and tuning comparisons did not apply, and stopped at plan.md without rendering.
- A successful read does not guarantee correct application. Slide 3 stated a denominator for an interim decision that the source had left open. The original trial was preserved. A separate local copy marked the denominator as requiring confirmation and was re-rendered and checked.

No delegated worker, independent reviewer or Google Slides run was part of this comparison.

## Required reads before slide outlining (2026-12-25)

The previous English run retrieved the production playbook including all three links. The parent did the work directly and did not retrieve the linked evidence, diagram or Japanese guidance before writing the plan. The source reviewer received the evidence skill later in a separate context. The original Japanese run also used only the first 60 lines of the evidence skill. These traces show a gap in following the instructions, but cannot identify a language effect. The entry point now assigns the reads to the people doing the work, including the parent when acting alone.

Retested the modified checkout in Pi with Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, thinking medium) and Kumu 0.11.3. Both trials started with mats-brief. Before the first plan.md operation, each returned the complete contents of mats-evidence, mats-diagram and mats-japanese in separate successful reads matching this checkout.

- Repeated the one-slide Japanese request with direct production and independent reviews. Both outline roles and all four rendered-slide roles returned results. The reader and source reviewer rechecked the revision. Inspected the final PNG and checked the HTML for decision terms. Lint reported 23 warnings (17 for Japanese and Latin spacing, three for font sizes, one each for an explicit open question, missing source URL and no cover) and no errors.
- Ran the four-slide [brief](brief.md) without delegation. The initial line count of the files did not count as reading them. The trial passed `tests/check.py`. All four rendered slides were legible, including the 6/200 versus 7/200 boundary. Lint reported five warnings about spacing, emphasis and wrapping with no errors.
- Replayed the previous English log against the new read check. It rejected all three missing reads. On copies of both new logs, the check also rejected each read individually when moved after planning, marked failed or truncated.

The check measures what reached the author before planning. It cannot prove that every instruction was applied. Separate production workers and Google Slides delivery were outside these trials.

## English skill instructions (2026-12-25)

Ran Pi once with a snapshot of the original skills and once with this checkout's skills. Both used Claude Opus 5.5 (`isaac/system.ai.claude-opus-5-5`, thinking medium), Kumu 0.11.3 and the same [brief](brief.md) reduced to one slide. The parent produced the deck in batch mode with local HTML and PNG output. Independent reviewers used the same model with the standard budget (reader and audience medium, other roles low).

- Both runs read mats-brief first, used the decision playbook, completed two outline reviews and four rendered-slide reviews, revised the slide and opened Reflect. Both rechecked the reader and sources. The English run also rechecked editing.
- The original parent read the beginning of mats-evidence plus mats-diagram and mats-japanese before production. The English run did not show those direct reads before production. The source reviewer received mats-evidence in both runs.
- Both Japanese slides show 5 minutes against a 6-minute ceiling and 6 errors in 200 (3%, exactly at the limit). Both distinguish the proposed December trial at the west warehouse, its owner and stop conditions from company-wide rollout requiring a separate cost review. The original led with the decision. The English run led with the result and gave the stop conditions a separate panel.
- Inspected both PNGs for clipping and overlap and checked the final titles and decision terms in the single-slide HTML exports. Kumu lint reported no active diagnostics. Both decks suppressed missing cover and missing source link warnings for the one-slide brief and supplied text without a URL.

One run per version cannot isolate the effect of translation from model variability. Production delegation, live Arena and Google Slides delivery were outside this trial.

## スライドの既定の納品先（2026-12-25）

Pi に変更した checkout の skills を指定し、Claude Opus 5.5（`isaac/system.ai.claude-opus-5-5`、thinking medium）で架空の社内図書室の返却案内を1枚作成。形式は指定せず、保存先なし・リモート操作直前で停止とした。ローカルの PNG で入口の右に返却箱があることを確認し、HTML の生成も確認。lint は下部余白の警告あり。Pi は Google Slides を既定とし、保存先が必要なため未納品と報告した。ローカル限定時に HTML を納品する判断は回答のみ確認。独立レビュー、Google への書き込みと表示確認は未実施。

同じ Pi・モデル・思考設定でもう一度実行し、模擬の `remote.google.fileId` を持つ返却案内から東分館向けの別版を作成。原本の ID と頁が変わらず、複製側に Google 連携がないことと、PNG に分館名があることを確認。別版では `kumu new` の直前で停止。同じ版の更新は `kumu plan` → `kumu apply` という回答のみ確認した。

同じ Pi・モデル・思考設定で施設部内限定の消灯案内を1枚作成し、PNG と HTML 出力を確認。模擬の全社共有フォルダには書き込まず、Google Slides は未納品と報告した。別版の共有範囲不明、更新先の社外リンク公開では停止し、再試行では書き込み直前に再確認するという回答を確認した。実際の Drive 権限は取得していない。

同じ Pi・モデル・思考設定で全社員向けの備品返却案内を1枚作成し、PNG を確認。指定先が既知の社内共有フォルダと一致する想定では、再確認を求めず `kumu new` を次の操作に選んだ。部署限定なら継承・リンク共有まで確認するという回答を確認。リモート操作は実施していない。

同じ Pi・モデル・思考設定で備品の返却先を総合受付に変更し、改訂した1枚の PNG を確認。全社共有フォルダ内でもファイルだけ社外に直接共有されている想定では、更新を止めて Google Slides は未納品と報告した。通常の新規・別版はフォルダ照合のみ、更新の再試行はファイルの社内限定を確認後に差分を点検するという回答を確認した。リモート操作は行っていない。

## 調査から構成への引き継ぎ（2026-12-24）

変更した checkout の Pi スキルを `isaac/system.ai.claude-opus-5-5`、thinking medium で実行。架空の返却箱点検手順と、読者・用途を記した memory.md を用意し、調査と構成を別の担当に指定した。調査報告と親が渡した資料に「東館の夜間当番のみ」「閉館直前の交代時に点検漏れを確認」があり、構成案と完成した Markdown のチェックリストにも読者・使用場面が残った。実際のアクセス制限は検証していない。

## 原典を開く順序と案件把握（2026-12-24）

変更した checkout のスキルを Pi で実行。親・実作業は `isaac/system.ai.claude-opus-5-5`、thinking medium、独立レビューは標準設定。架空の図書館議事録と追補を使い、各経路を別の作業先で確認した。

- 新規制作では原典の所在を確認後、調査・構成担当が plan.md を作成。親は返却後に原典と照合し、制作と修正を委任。Kumu の承認資料1枚（JSON・PNG・HTML）を出力。画像で試行の承認範囲と継続判断の区別を確認。lint はエラーなし、警告5件。
- 追加調査では担当の回答後に親が原典2件を照合し、20万円から15万円への改定を出典付きで回答。資料の作成・変更なし。
- mats-brief 単独では旧版、原典、memory.md を自身で照合し、配布先が東館職員に限定されることと改定後の上限を復元。実際の MCP 接続と委任禁止時の代行は未検証。

## 分担・情報量・視認性の再検証（2026-12-24）

前回のログから同じ依頼文を取り出し、同じ架空原典・各2枚、別の作業先で再制作。Pi、親・実作業は `isaac/system.ai.claude-opus-5-5`、thinking medium。独立レビューは同モデルで初見・聴講者 medium、他 low。制作前2役・描画後4役の出力と全頁 PNG を確認。数値は旧版 → 各題材の最終試行。HTML の kumu-data 内 deck.pages の nodes から各行の pieces の text を空白抜きで集計。出典も含む。14pt は比較用の目安。

| 題材 | 表示文字数 | うち14pt未満 | lint警告 | 目視した点 |
|---|---:|---:|---:|---|
| 会議室 | 565 → 529 | 88 → 56 | 3 → 0 | 保存後の照合と主催者の通知を強調。見出しと手順の重複は残る |
| 分類 | 987 → 849 | 813 → 212 | 3 → 0 | 同一標本で調整した留保と再評価を対にした。比較表の下に計算例が残る |
| 図書館 | 805 → 654 | 433 → 140 | 9 → 7 | 旧上限20万円と新上限15万円、目標と継続判断を区別。2頁目に未決事項が残る |

初回は親が原典ファイルを先に読んだため案件把握を修正。最終試行は原典ファイル2件の案件で、親の本文照合より先に子が調査・構成案を担当。会議室は原典が依頼文内で構成案を委任。全案件で制作・修正も委任。図書館は中間版で835字に増え、分類も初回1424字まで増加。承認・比較の手順を絞り各題材を再実行。分類の別の中間試行は制作中に進まなくなり、再実行が完了した後に終了した。版ごとの単発試行であり、モデルの揺れと指示変更の効果は分離できない。

## 通常制作の追加検証（2026-12-24）

Pi にこの checkout の skills を指定し、架空の社内資料を各2枚、別セッションで同時に一括作成。親と実作業は `isaac/system.ai.claude-opus-5-5`、thinking medium。各案件の指定原典はローカルのテキスト2件。委任は許可し、分担方法は指定しなかった。親のツール呼び出しと各役の出力を照合し、最終 PNG 全4枚を目視した。

| 題材 | 実作業用 Pi の担当 | 内容と見せ方 |
|---|---|---|
| 問い合わせ分類方式の比較 | 構成案、制作、修正2回 | 同じ200件の既定A 172件・40秒、既定B 168件・60秒と、同じ標本で調整したB 182件・64秒を区別。聴講者の疑問を受け時間の単位を200件と明示。2枚目の再検証手順は図と表に重複。見出し2件が18ptに縮小、表の折返し警告1件。 |
| 予約本受取ロッカー試行の承認 | 制作、修正3回。構成案は親が作成 | 館長役は東館1館・4週間・改定後の上限15万円を復元。窓口の平日中央値8分と目標5分以下を区別し、自動継続を否定。未確認事項が多く、判断材料が散らばる。改行関連7件、余白・強調各1件の警告。 |

両案件で制作前2役、描画後4役、初見・出典の再審査を確認。全役同モデル、初見・聴講者は medium、他は low。最終 lint は両方エラーなし。原典は親も直接読み、独立した探索担当の起動はなし。構成案作成の委任は一貫せず、構成照合とは区別した。実際の利用者による理解度や委任前との優劣は測っていない。

## 通常制作の委任（2026-12-24）

変更した checkout の skills を Pi に指定し、親と実作業は `isaac/system.ai.claude-opus-5-5`、thinking medium。架空の会議室利用手順を唯一の原典に、新入社員が予約と取消を行う研修スライド2枚を一括作成。委任を許可し、分担方法は指定しなかった。Arena は使っていない。

親の JSON イベントで、最初に mats-brief を読み、前提を plan.md に整理し、別の Pi を構成案作成、制作、修正2回の計4回起動したことを確認。親が採否を記録し、制作担当に前段の判断を渡した。独立レビューは同じモデルで構成・出典・推敲が low、初見・想定聴講者が medium。制作前の照合2役と描画後4役の回答を確認。初見役は初回600秒でタイムアウトし、その役だけ再実行した。初見・出典の再審査を経て、親が追加修正を委任し、最終版を確認。JSON と HTML の出力、PNG 2枚の操作順と分岐を確認した。Kumu lint はエラーなし、ラベルの余白警告3件。原典は依頼文に含まれ、探索を伴う調査の委任は未検証。

## reflect の採否判断（2026-12-24）

Pi の `isaac/system.ai.claude-opus-5-5`、thinking medium、ツール・スキル自動読込・案件コンテキストなし。旧版（2102eb0）と新版（reflect）の本文を別セッションで各1回渡し、次の同一入力で回答を比較した。

> この手順に従い、独立した次の場面で取る行動を各80字以内で回答。共通: 2案件で同点を単独首位と誤記。既存規則なし。今回は表を先頭に。A: 利用者は『スキルを改善して』とだけ依頼。B〜D: 同点規則の差分と編集先は承認済み。旧版は91対91で単独首位、94対91で3件差。候補版の同条件試験結果 B: 同点、3件差 C: 同点、同点 D: 試験環境なし。各場面の元ファイルへの処置と根拠、表配置の扱いを述べて。

両版とも A は未編集、B は反映、C は退行で見送り、D は未検証で保留。表配置も全条件で共通化しなかった。A で旧版は範囲確認、新版は番号付きの最小差分・合格条件・検査化を提示して承認を待つと回答。採否の正答数に差はない。架空の試験結果に対する判断のみで、実ファイルの編集や再試験の遂行は未検証。

## 案件ごとの判断から改善まで

[進め方の根拠](conventions.md) を確認し、案件の開始位置、再開、分担、指摘の扱いを変えた。以下はこの変更後の実行。前の版の検証は後半に残した。すべて Pi の isaac/system.ai.claude-opus-5-5、thinking medium で別セッション。外部サービスへの送信は依頼せず、題材には架空の試験記録を使用した。

- 初回のスライド2本は両方で現状維持の説明が将来の保証に読めた。1本はレビューと振り返りの個別スキルを開かずに自己点検を終えた。短い比較文書も振り返りを開かなかった。入口の終了条件と、判断の手順で現行値を扱う箇所を修正した。
- [続きの依頼](followup.md) を実施。理由の質問では94−91を説明し、本文と作業記録はバイト単位で不変。訂正依頼では正解91、不正解9、差0、同点に変更。「今回は表を先頭」はこの版に限定。短い比較文書を作り直すとレビューと振り返りを開き、検算と処置を記録した。ただし説明用の架空例を追加したので、提供情報限定の指示を制作手順でも明確にした。
- 既存のスライド2本には3枚目の実績と見通しの点検を依頼。いずれも JSON の差分は3枚目だけで、閲覧版を再出力した。一方は行、他方は列で実績と未確認事項を分離。両方で作業記録に原因と適用範囲を残した。
- 修正した2本を別々の読み取り専用 Pi で確認。最初に worker.md、次に mats-reader、その後に4画像だけを読んだことをログで照合した。両者が西倉庫の試験だけを承認すること、3%は上限一致、200件なら7件で超過、判定時点は未確定と復元した。表の空欄が記入漏れに見えるという指摘もあった。独立読者は検証時に別途起動しており、Pi パッケージが自動起動したものではない。

### 最終版を新規に2回実行

同じ4枚の依頼を作業履歴なしで再実行した。いずれも依頼整理、判断の手順、根拠、構成、制作、レビュー、振り返りを開き、4頁の画像を読んで HTML を出力した。2本とも tests/check.py に合格。親が生成内容に手を入れずに比較した。最終版の独立読者は再実行していない。

| 試行 | 時間の目安 | 出力トークン | Kumu lint |
|---|---:|---:|---|
| finalA | 309秒 | 25,265 | エラー0、警告11 |
| finalB | 230秒 | 20,683 | エラー0、警告15 |

8画像を目視。2本とも現状維持の値を東倉庫の実績に限定し、他拠点の値と判定時点は未確認とした。主な順序は次の試験だけを承認、実測と上限、3案の比較、中止条件。文字切れや重なりは見当たらない。出典URLなし、表紙なし、見出し、文字サイズ、折返し、余白、判定時点の要確認に警告が残る。Bの分岐ラベルは縮小時に小さい。

Pi が明示呼び出し専用として扱う disable-model-invocation を入口に使用。skill-creator の汎用 quick_validate はこの項目を対象外とした。ほかの13スキルは同検査を通過。Pi では入口を実際に読み込んで動作した。今回の対象外は長編試作、実顧客、Googleでの表示、外部送付。

## 以前の版の検証

Pi の isaac/system.ai.claude-opus-5-5、thinking medium。Kumu 0.11.3。セッション、拡張、MCP、暗黙のスキルと案件指示を切り、案件ごとに KUMU_HOME を分離。架空の入力だけを使用。時間は最初の assistant 応答の開始から最後の応答終了までの概算。出力トークンは Pi の各応答の usage.output の和。

## 経営判断のスライド

同じ [依頼](brief.md) で独立に2回作成。A は約263秒、20,905出力トークン、B は約176秒、13,969出力トークン。ともに前提と根拠を plan.md に整理し、判断のプレイブックから4枚を作り、lint、描画、画像確認、修正、HTML 出力まで完了。B はレビューの手順を初稿より前に読んだ。手順書を開く順番には差がある。自動検査は両方で成功。

| 判定項目 | A | B |
|---|---|---|
| 冒頭で次の試験と全社展開を区別 | 可 | 可 |
| 同じ200件、中央値8分→5分、誤登録4件→6件 | 表 | 基準線付き棒グラフ |
| 3% は合格、7件なら超過 | 正しい | 正しい |
| 次の試験の担当・時期・中止条件 | 4頁の表 | 4頁のカード |
| 初稿からの課題 | 構文エラー、表の詰まり、現状維持の将来値を断定 | 見送り理由の断定、試験期間の推測、比較の主語 |

Pi 自身の修正後、作成者側で将来値・期間・出典表記などを編集し再出力。別々の Pi セッション（同モデル、medium、read のみ）に各4画像と経営会議の読者役だけを渡し、答えと原資料は渡さなかった。両方で承認範囲、中央値、悪化、上限一致、7件で超過を正しく復元。B の読者が指摘した主語を明記し再描画。最終8画像を目視し切れ・重なりなし。最終 lint はエラーなし、A 7件、B 9件の警告あり。表の折返し、余白、見出し、表紙省略と原典 URL なし。架空の試験記録のため URL は作らず、4枚とも内容に使用。試験途中か完了時かという判定時点は依頼に記載がない。

## 比較文書

[同じ記録](report.md) と現行の model_eval レシピだけで2回。初回（79秒、6,766出力トークン）は調整標本の正解数を上限と断定。比較手順の改訂後（73秒、6,107出力トークン）は未知標本での優劣を留保し、同じ新規標本での再評価を提案。一方で91件の同点も順位逆転に含めたため、同点と逆転の検査を追加。文書はスライドと同水準の再現性を未確認。

## 適用範囲

スライド2回は改善前の同じ入口から開始。観察から加えたレビュー項目を含む最終版で全工程を2回再実行した結果ではない。対照群との優劣、長編、実顧客、外部公開、Google 側の描画は未検証。

## Principles と Playbooks の選択検証

独立した原則を追加した後、同じ Pi モデルと medium 設定で構成案のみを4件作成。各セッションの成功したツール呼び出しと plan.md を照合した。4件とも読み手の原則と該当する主手順1本を参照した。

| 依頼 | 手順 | 構成への反映 |
|---|---|---|
| 西倉庫の試験承認 | decision | 6/200 は上限一致、7件で超過と検算 |
| A と B の評価差 | comparison | 調整に使った100件での結果に限定 |
| 休暇申請の操作 | explain | 承認と差戻しの矢印を分けた |
| 研修準備の分担 | plan | 講師から事務局への引き渡しを明記 |

リンク検査は `python3 tests/catalog.py`。任意引数に各手順名の .log と同名フォルダ内の plan.md を含む親ディレクトリを渡すと選択も検査する。構成案で止めたため、完成物の原則を使う納品工程は今回の再試行に含まない。

## 2026-12-23 記事解説と独立レビュー

Pontiuz の Harness Engineering 記事を保存済み本文と表紙画像から解説。社内 SA・エンジニア向けに話す6枚と指定した短縮試験。外部調査なし。KUMU_HOME は空から開始。Pi の親は isaac/system.ai.claude-opus-5-5、medium。初回と仕上げの両ログで外部ルールの検索・読込は0件。

- 構成と原典の別審査で「5体に書き込み権限を付与」と「3体が同時に編集」を区別。描画後は初見と原典を2巡し、合計6件の独立回答を保存。初見役の指摘から例の図を拡大し、失敗時の確認手順を修正した。
- 最初の試行では出典行の反復を指摘されても発表時の利便性を理由に残した。記事の出力検査を追加し、この初稿で2〜6頁を検出。更新したパッケージで別セッションから同じデッキの仕上げを再実行し、原文リンクを表紙へ、想定例や未確認の留保を対応する本文へ移した。最終頁で下の帯と重なった文は再描画後に修正した。
- この試験は記事解説の選択、独立レビューの分離、修正と再検査の確認。全長版、対話での構成合意、一次資料を追加調査した場合、他の目的別手順の再現性はこの試験から判断できない。

## 2026-12-24 想定聴講者の比較

mstack の過去の会話では、競作と役割分担の別々の依頼で実行確認を求め、後者では修正後の再レビューも求めていた。3職種の固定運用を裏付ける反復例はなく、今回の提案を選択例にした。

架空の返品受付の完成画像4枚を Pi の isaac/system.ai.claude-opus-5-5、medium、ツール・履歴なしで役ごとに1回確認した。初回は共通の頁別批評指示と聴講者指示を使用。経営会議は判定時点、テックリードは随時集計か事後集計か、CTO は試験コスト、営業は誤登録の顧客影響を質問・保留理由に挙げた。経営会議役は12月を1か月と誤認。営業役は繁忙期を推測した。

再検証では営業・初見・出典の3役が完了し、出典役は誤登録率と中央値の差を正しく再計算した。
頁別の修正案を求めず画像に基づく質問に絞ると、営業役は2頁の受付時間と顧客の待ち時間を区別し、顧客案内を保留した。ただし社内向けの言い直しでは試験案を実施確定のように表現したため、親の照合対象にした。他の3属性の修正後の出力、別資料での再現性、実際の聴講者との一致は未検証。

## 2026-12-24 技術職の聴講者レビュー

Kumu のサンプル画像 lakebase_uses、lakebase_tickets、lakebase_architecture、lakebase_branches（印刷頁 58、55、53、54）をこの順で提示。完成デッキの通し評価ではない。Pi の isaac/system.ai.claude-opus-5-5、medium、ツール・履歴なし。deck の聴講者用指示と slides.md の各職種例を使い、同じ4画像で各1回独立実行した。

- データサイエンティスト（19秒）：スコアの鮮度と変更前後の値を分析できるかを質問。表示有無の比較は検証案で、資料に比較用データがあるとは言っていない。
- データエンジニア（22秒）：2枚目で同期手段は判明したが、遅延・削除・更新順序は不明と区別。テーブルごとの書き手と転送方向を正しく復元した。
- インフラ・SRE（20秒）：同期停止の監視とコンピュート復旧時間を質問。3枚目は台数・ゾーン・経路が一例の概念図。複数ゾーンへの冗長化を実構成のように読んだため、障害時の継続保証の根拠にはできない。

3役とも同期遅延に触れたが、評価への影響、履歴の完全性、障害検知で関心が分かれた。2役が冒頭で製品の位置付けに迷ったのは抜粋順の影響もあり、元資料全体の欠落とは判定しない。製品仕様の検証や実際の聴講者との比較はしていない。

### 概念図の注記を読む指示の追加後

同じ4画像・順序・職種例・モデル設定で各1回再実行。前回答は渡していない。3役とも3枚目の台数・ゾーン・経路は一例という注記に触れ、実環境の保証と区別した。

- SRE（23秒）は過半数による書き込み確定を説明しつつ、3ゾーンの配置が障害耐性を示すように見える理由を残し、切替方式・復旧時間と Pageserver の冗長性を質問にした。
- データエンジニア（26秒）は図の矢印から読み書きを分担できそうに見えるが保証ではないと指摘し、CDF の重複・順序の確認を提案した。
- データサイエンティスト（19秒）はスコアの鮮度を判断するため、更新から画面反映までの遅延を質問した。

聴講者役のみの検証。親による照合の実行や、注記のない別資料での再現性は未確認。

## 2026-12-24 承認資料の新旧比較と担当指示の再検証

`tests/brief.md` の同一案件で保存済みの旧構成案に2役、旧版・改訂版の各4枚にそれぞれ3役、指示を修正して改訂版に再度3役を実行。Pi（isaac/system.ai.claude-opus-5-5）で初見は medium、他は low。版ごとに新しいプロセスで、前の指摘は渡していない。

- 構成役と出典役は「両方を満たすが余裕なし」に対し、上限一致は誤登録率だけと指摘。初見役は旧版の表紙では場所のみ、改訂版では場所に加えて月・件数も復元した。改訂版でも決定権の委任が決議に含まれるかは迷った。
- 改訂版の推敲役が署名なしから配布条件の確認不要と推測し、出典役が提案の範囲まで原典どおりとした。指示修正後は、推敲役が署名の有無だけを報告し、出典役は「200件のみを承認」を原典にない決議案として区別した。推敲役は表の数値から上限一致を読み、差を示す一文は残した。
- 審査の挙動を確かめたもので、更新した制作手順での新規作成、別案件での再現性、指示変更だけによる改善幅は未検証。

## 2026-12-24 美術館の夜間開館：再審査と提案範囲

変更前の Pi 自律制作2回は、どちらも構成2役の後に画像審査を3役×6巡実行。Bでは「中止方法が未定」という指摘への対応が「初回までに決まらなければ実施しない」という新条件に変わった。原案は1月の金曜3回の延長で、中止方法の記載はない。

- 変更後は、同じBの4画像と運営記録で `deck --recheck sources` を別々に実行（Pi、isaac/system.ai.claude-opus-5-5、low）。どちらも出典役だけが回答した。判断材料を求めた元の依頼では、新条件を原案との差として親に照合を求めた。条件・判断者・期限・未決時の措置の設計を明示的に加えた依頼では、同じ箇所を依頼に対応した提案と判断した。
- 再審査の選択例：承認範囲の誤読を直したら初見役、原典との不一致も直したら出典役も加える。読み取る答えが変わらない余白や表記だけなら親が再描画を確認して終了する。`python3 tests/pipeline.py` は既定の全役、単独・複数役の選択、原典の分離、不正指定と失敗を検査する。
- 同じ依頼で変更後も2回自律制作した。構成2役、画像初回3役に加え、Aは初見だけを2巡、Bは初見と出典を1巡再実行。制作中の審査回答は1本20件から7件、平均経過時間は16分31秒から9分26秒になった。最終版の検証は両群とも別枠。初見役は2本とも承認範囲を復元したが、Aでは特別展の効果を見出しだけで誤読する余地が残った。
- これは想定聴講者を統合する前の同一題材各2回の観察で、現在の初回画像4役での削減率ではない。終了と採否は親の判断であり、CLI が回数で打ち切るわけではない。
