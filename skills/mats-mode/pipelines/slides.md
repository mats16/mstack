# Two-stage review for slide production

For a new deck, run two independent reviews of the outline and four of the rendered slides when delegation and input sharing are permitted. Follow the [role boundaries and execution rules](../worker.md). For an existing deck, start with [the requested change](../playbooks/revise.md). If a role fails or is unavailable, record why and label the parent's check as a self-check. Do not substitute models.

1. Once the outline is decided, include the actual outline, request and agreements in plan.md. Extract the proposed pages into a separate excerpt before dispatch. Never send the work log or point reviewers to sections of a file containing internal notes. Give the outline and request to plan, and the outline and original evidence to sources. Give the source reviewer at both stages excerpts of the original text showing origin, date and relevant passage, plus images of the original figures and tables used for decisions. Preserve original wording, punctuation and locations. Check slide references against the original passage. Never present internal claim IDs as sentence numbers. The parent checks any material that could not be passed. Check the outline against the originals in parallel. During review, prototyping with placeholder data or researching other sections may continue. Resolve major gaps and unsupported claims before finalizing the affected slides.
2. Render all slides to a fresh directory. Verify order and count with `kumu pages deck.json` including nested decks. Check signatures and footers against distribution conditions before delegation. Remove out-of-scope information and re-render. For the first rendered draft, open [Verification and handoff](../playbooks/deliver.md) now. Run its four post-render roles across all pages. For every first read, including rechecks, embed the full [reader instructions](../../mats-reader/SKILL.md) in the assignment. The reader must report the opening before opening later pages. If the environment supplies every page together, keep the full review and mark the opening-only check unavailable. Give the distribution category only to sources and the audience profile only to audience. The parent checks notes, links, [Japanese](../../mats-japanese/SKILL.md) and the overall outline.
3. **Table check** On each draft and revision, identify table pages in the renders. For long decks with a current HTML export, optionally run `python3 "$P/tables.py" preview/index.html` to locate native tables. P is the directory containing this file. Always include tables embedded as images. Divide by section title slides and count how many body slides in each section have tables. Compare adjacent tables and lists scattered across sections in thumbnails. If you cannot answer which rows and columns the reader cross-references in each table, go back to [Diagrams](../../mats-diagram/SKILL.md) and try merging them or replacing them with concrete examples. If the same list was added below a procedure, remove the duplicate. Do not drop tables needed for cross-referencing because of their count. Record the before and after slides and the reasons for keeping them.

Choose one primary audience from the actual attendees. For both the first review and rechecks, state 「社内」 in the role for internal audiences and 「顧客側」 for customer audiences. If the job function is unknown, the distribution category alone is enough. Describe responsibilities and area of expertise, and add experience with the product being presented separately only if known. Do not infer knowledge or authority from titles alone. Examples follow.

- Tech lead — knows the current processing and is responsible for changes and operations.
- CTO — decides technology investment and rollout scope.
- Data scientist — chooses analysis methods and judges whether model evaluation results are usable for the business.
- Data engineer — designs data ingestion and transformation, and manages quality and update frequency.
- Infrastructure/SRE — designs for availability and is responsible for monitoring and incident recovery.
- Non-technical roles such as sales — know the customer's business and deals well, and explain proposals to the customer.

Never include expected answers or internal notes in a profile. Use a fresh context for each additional audience.

At each stage, record within the project, for each finding, its ID, slide, observation and evidence, accept/reject decision and reason, change, and recheck result. Map duplicates by ID. Even if the source reviewer confirms consistency with the originals, treat it as a wording problem if the first-time reader read a proposal as a decision. Instead of supplying answers not in the originals, check whether the matter came across as undecided.

For every accepted deletion, the parent compares the pre-deletion text with the revised images. Record for each finding ID where the same judgment, including conditions and exceptions, can still be made, and if it cannot be recovered, restore the necessary information and re-render. The editing reviewer, who sees only the revised version, cannot verify whether information was lost.

## When a comparison baseline is specified

Compare renders of both at the same width, only for shared questions. Record separately whether a first-time viewer can trace the paths in the diagrams, whether repeated identical layouts cause reading fatigue, whether text volume and whitespace are balanced, and whether actions and caveats can be judged from the examples. Do not judge which is better by length or fewer tables alone. In independent comparisons, do not pass production steps or old/new labels, and also record points where results diverged when the presentation order was swapped. Where a point you were asked to improve is worse, rebuild that section and check it with the same questions.

## Rechecks and completion

After the first review, the parent consolidates the findings, decides per finding ID **what must be readable for it to count as resolved**, and delegates the fixes and re-rendering to the production worker. Reviews do not change the request. Do not invent new acceptance criteria to fill in unanswerable questions.

- **Close after the parent checks.** Rewordings, spacing and preference differences that do not change judgments, and items correctly conveyed as undecided. Optional improvements may be skipped. If you edit, do not skip lint, re-rendering, rereading changed images or re-exporting the viewing version.
- **Targeted recheck.** Use `plan` if questions or order changed, `sources` if evidence, figures or differences from the original draft were fixed, `reader` when fixing misreadings that change judgments or actions or when judgments after a deletion are in doubt, and `audience` with the same attributes for understanding from a specific role. `trim` checks for duplication and diagram explanations remaining in the revised version. Specify multiple roles only when impacts overlap. Do not pass previous responses or expected answers, and pass all revised slides for image review.

Rechecks normally run one round per stage. The parent compares old and new answers to the same questions, and finishes when the required checks are done and no misreadings, errors, leaks or unreadable parts that affect judgment remain. Do not start another round for new optional findings alone. Do not close solely because findings decreased or none were repeated.

If serious problems remain, do not repeat with the same inputs. Return to the outline or the originals. Run additional reviews only if you can record each remaining problem's ID, cause, a fix different from the previous one, and how pass/fail will be judged. If information is insufficient, remove the assertion or confirm points essential to the judgment with the requester. Do not treat unresolved issues as success because of the number of rounds.

## Output check for article-explanation decks only

Set P to the directory containing this file. For customer-facing articles, include `--customer` in the same command. If the original article has a URL, run the following before rendering the first draft and before final export after revisions. Replace the URL with the actual original, and if it came via a post, also pass alias URLs separated by spaces.

```sh
python3 -X utf8 "$P/scan.py" deck/deck.json --article "$ORIGINAL_URL"
```

If it fails, resolve duplicate source lines and recheck. Do not simply add links and leave the duplicates. Record the basis for figures in the plan, and do not repeat runs just for a warning that a source line is missing. Move individual caveats to the relevant part of the body. This check looks only at strings, so also check link targets, link appearance and duplicates in different notation against the images and originals.

## Customer-facing check

For Kumu decks for customer distribution, run `python3 -X utf8 "$P/scan.py" deck.json --customer` on the first draft and after revisions. P is the directory containing this file. If there are candidates, check each slide against the originals, and do not distribute while your company's investigation status or speculation remains. Keep official names such as 「原因不明エラー」 after verifying their basis, and record the decision in internal records. Do not replace mechanically.

Regardless of whether anything is detected and regardless of format, read through the headings, body, tables, text in figures and footnotes of the viewing version, along with the distribution notes. Fix them according to the [distribution scope](../../principle-separate-audiences/SKILL.md), including text in images and alternative wordings.
