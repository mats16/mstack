# Two-stage review for slide production

Following the [division-of-labor rules](../worker.md), the parent runs two reviews before production and four after all slides are rendered, each in a separate context. Do this only within the scope where delegation and passing materials to models are permitted. In Pi, use review.py below. P is the absolute path of the directory containing this file, and MODEL is a provider-qualified Pi model ID matching the parent (e.g. isaac/system.ai.claude-opus-5-5). Explicit instructions take precedence. Python 3 and Pi are required. Replace inputs in the command examples with the materials actually used. Each role runs in a separate process without tools. Specify only the needed files as input, and never pass directories containing confidential data wholesale.

1. Once the outline is decided, prepare plan.md including the request and agreements. Source names alone cannot be checked. Give the source reviewer at both stages excerpts of the original text showing origin, date and relevant passage, plus images of the original figures and tables used for decisions. The parent checks any material that could not be passed. Check the outline against the originals in parallel. During review, prototyping with placeholder data or researching other sections may continue. Resolve major gaps and unsupported claims before finalizing the affected slides.
2. **Table check** For the first draft and after revisions, export that version with `kumu html deck/deck.json --out preview` and confirm which slide numbers have tables with `python3 "$P/tables.py" preview/index.html` (use a separate output directory per version). If HTML cannot be produced or the format is unsupported, pick them out from rendered images. Divide by section title slides and count how many body slides in each section have tables. Compare adjacent tables and lists scattered across sections in thumbnails. If you cannot answer which rows and columns the reader cross-references in each table, go back to [Diagrams](../../mats-diagram/SKILL.md) and try merging them or replacing them with concrete examples. If the same list was added below a procedure, remove the duplicate. Do not drop tables needed for cross-referencing because of their count. Record the before and after slides and the reasons for keeping them.
3. Render all slides to a new output directory. Check input order and slide count against deck.json. Before delegating, the parent also checks default signatures and footers in the images against distribution conditions, removes any out-of-scope information and re-renders. Give the first-time reader and the editing reviewer only the full set of slide images each, the [audience](../../mats-review/audience.md) the full set of slide images plus only the agreed role and background knowledge, and the source reviewer the same images and the originals. The parent separately checks notes and links, and inspects the [Japanese](../../mats-japanese/SKILL.md) and the overall outline.

Following the [model selection guide](../models.md), normally use `--parent-model` to apply per-role settings. Switch to `--model` only when explicitly told to use the same model for all roles this time. Both use the saved reasoning budget.

In Pi, run each command directly, without fixed-time waits or background launches. Launch Arena after incorporating findings from the outline review.

Choose one primary audience from the actual attendees. For both the first review and rechecks, state 「社内」 in the role for internal audiences and 「顧客側」 for customer audiences. If the job function is unknown, the distribution category alone is enough. In `--audience`, describe responsibilities and area of expertise, and add experience with the product being presented separately only if known. Do not infer knowledge or authority from titles alone. Examples follow.

- Tech lead — knows the current processing and is responsible for changes and operations.
- CTO — decides technology investment and rollout scope.
- Data scientist — chooses analysis methods and judges whether model evaluation results are usable for the business.
- Data engineer — designs data ingestion and transformation, and manages quality and update frequency.
- Infrastructure/SRE — designs for availability and is responsible for monitoring and incident recovery.
- Non-technical roles such as sales — know the customer's business and deals well, and explain proposals to the customer.

For the source reviewer, at the outline, post-render and recheck stages alike, specify `--distribution 顧客向け` for customer distribution and `--distribution 社内向け` for internal sharing. Omit it for other uses. When delegating on the host, also tell the source reviewer the distribution category.

For the first run, use Bash and, after rendering, list in an array every image checked against the slide order and count in deck.json. Below is a three-slide example. Use the same shell array for additional reviews, and do not re-collect images by filename order.

```bash
python3 "$P/review.py" plan --distribution 顧客向け --parent-model "$MODEL" --out agents/plan-1 --inputs plan.md --sources source/article.md source/figure.png
images=(preview/p1.webp preview/p2.webp preview/p3.webp)
python3 "$P/review.py" deck --distribution 顧客向け --audience "顧客側の倉庫の現場責任者。現行の検品手順は知っている" --parent-model "$MODEL" --out agents/deck-1 --inputs "${images[@]}" --sources source/article.md source/figure.png
```

Check additional roles through independent delegation on the host, or in Pi by limiting the check to that role. Change the attributes and output directory for each role.

```bash
: "${images[0]:?初回の確認済み画像配列が必要です}"
python3 "$P/review.py" deck --recheck audience --audience "${AUDIENCE:?立場を指定}" --parent-model "$MODEL" --out agents/audience-2 --inputs "${images[@]}"
```

Replace the --audience examples to fit the project, and do not include correct answers or internal notes. Omit `--audience` only when both the audience attributes and the distribution category are unknown, and check whether audience.md identified the target. Use a new output directory every time. Do not hide exit codes with pipes, and confirm that every role finished and check its response. When substituting independent delegation on the host, keep the same input boundaries. If a role is prohibited, unavailable or fails, record the unrun roles and the reasons, and the parent checks from the same perspective. Do not switch to another model on your own.

At each stage, record within the project, for each finding, its ID, slide, observation and evidence, accept/reject decision and reason, change, and recheck result. Map duplicates by ID. Even if the source reviewer confirms consistency with the originals, treat it as a wording problem if the first-time reader read a proposal as a decision. Instead of supplying answers not in the originals, check whether the matter came across as undecided.

For every accepted deletion, the parent compares the pre-deletion text with the revised images. Record for each finding ID where the same judgment, including conditions and exceptions, can still be made, and if it cannot be recovered, restore the necessary information and re-render. The editing reviewer, who sees only the revised version, cannot verify whether information was lost.

## When a comparison baseline is specified

Compare renders of both at the same width, only for shared questions. Record separately whether a first-time viewer can trace the paths in the diagrams, whether repeated identical layouts cause reading fatigue, whether text volume and whitespace are balanced, and whether actions and caveats can be judged from the examples. Do not judge which is better by length or fewer tables alone. In independent comparisons, do not pass production steps or old/new labels, and also record points where results diverged when the presentation order was swapped. Where a point you were asked to improve is worse, rebuild that section and check it with the same questions.

## Rechecks and completion

The first time, run every reviewer at each stage. Afterward, the parent consolidates the findings, decides per finding ID **what must be readable for it to count as resolved**, and delegates the fixes and re-rendering to the production worker. Reviews do not change the request. Do not invent new acceptance criteria to fill in unanswerable questions.

- **Close after the parent checks.** Rewordings, spacing and preference differences that do not change judgments, and items correctly conveyed as undecided. Optional improvements may be skipped. If you edit, do not skip lint, re-rendering, rereading changed images or re-exporting the viewing version.
- **Targeted recheck.** Use `plan` if questions or order changed, `sources` if evidence, figures or differences from the original draft were fixed, `reader` when fixing misreadings that change judgments or actions or when judgments after a deletion are in doubt, and `audience` with the same attributes for understanding from a specific role. `trim` checks for duplication and diagram explanations remaining in the revised version. Specify multiple roles only when impacts overlap. Do not pass previous responses or expected answers, and pass all revised slides for image review.

Also check the revised version against deck.json and specify all slides in order.

```bash
images=(revised/p1.webp revised/p2.webp revised/p3.webp)
python3 "$P/review.py" deck --recheck reader --parent-model "$MODEL" --out agents/deck-2 --inputs "${images[@]}"
python3 "$P/review.py" deck --recheck reader sources --distribution 顧客向け --parent-model "$MODEL" --out agents/deck-2b --inputs "${images[@]}" --sources source/article.md source/figure.png
```

The examples are separate cases. Rechecks normally run one round per stage. The parent compares old and new answers to the same questions, and finishes when the required checks are done and no misreadings, errors, leaks or unreadable parts that affect judgment remain. Do not start another round for new optional findings alone. Do not close solely because findings decreased or none were repeated.

If serious problems remain, do not repeat with the same inputs. Return to the outline or the originals. Run additional reviews only if you can record each remaining problem's ID, cause, a fix different from the previous one, and how pass/fail will be judged. If information is insufficient, remove the assertion or confirm points essential to the judgment with the requester. Do not treat unresolved issues as success because of the number of rounds.

## Output check for article-explanation decks only

If the original article has a URL, run the following before rendering the first draft and before exporting HTML after revisions. Replace the URL with the actual original, and if it came via a post, also pass alias URLs separated by spaces.

```sh
python3 "$P/article.py" deck/deck.json "$ORIGINAL_URL"
```

If it fails, resolve duplicate source lines and recheck. Do not simply add links and leave the duplicates. Record the basis for figures in the plan, and do not repeat runs just for a warning that a source line is missing. Move individual caveats to the relevant part of the body. This check looks only at strings, so also check link targets, link appearance and duplicates in different notation against the images and originals.

## Customer-facing check

For Kumu decks for customer distribution, run `python3 -X utf8 "$P/customer.py" deck.json` on the first draft and after revisions. P is the directory containing this file. If there are candidates, check each slide against the originals, and do not distribute while your company's investigation status or speculation remains. Keep official names such as 「原因不明エラー」 after verifying their basis, and record the decision in internal records. Do not replace mechanically.

Regardless of whether anything is detected and regardless of format, read through the headings, body, tables, text in figures and footnotes of the viewing version, along with the distribution notes. Fix them according to the [distribution scope](../../principle-separate-audiences/SKILL.md), including text in images and alternative wordings.
