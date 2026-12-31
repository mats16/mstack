# mstack

A skill set for creating Japanese proposals, explanations, comparison reports, and plans in any agent environment that can read the skills and use the tools needed for the task. Start with [mats-mode](skills/mats-mode/SKILL.md) in your project folder. Slide production and output use the Kumu CLI (verified with 0.11.4).

## Installation

### Codex plugin

```sh
codex plugin marketplace add mats16/mstack
codex plugin add mstack@mstack
```

In a new session, specify `$mstack:mats-mode`.

### Claude Code plugin

```sh
claude plugin marketplace add mats16/mstack
claude plugin install mstack@mstack --scope user
```

In a new session, specify `/mstack:mats-mode`.

### Pi package

```sh
pi install git:github.com/mats16/mstack
```

In a new session, or after `/reload`, specify `/skill:mats-mode`. The package is not published to npm. Install it from GitHub or from a local package.

### Trying local changes

From the repository root, install with `codex plugin marketplace add "$PWD"` followed by `codex plugin add mstack@mstack` for Codex, `claude plugin marketplace add "$PWD"` followed by `claude plugin install mstack@mstack --scope user` for Claude Code, and `pi install "$PWD"` for Pi. If a marketplace with the same name is already registered, remove that registration first. Do not register both the GitHub version and the local version.

## Using the shared skills

All three installations load the same `skills/`. For another environment, make that directory available and ask the agent to follow `skills/mats-mode/SKILL.md`. No other agent CLI, plugin or model configuration is required. Use Kumu for slides. The article and customer scans use Python 3 and `kumu pages`. The optional table locator also uses Python 3.

Use the session's own delegation tools if available. Without them the parent can still do the work and report self-checks. Independent review requires a fresh context with restricted inputs. The [worker guide](skills/mats-mode/worker.md) describes the boundaries.

### Upgrading

- Replace `article.py DECK URL` with `scan.py DECK --article URL` and `customer.py DECK` with `scan.py DECK --customer`. You can combine the flags.
- If you invoked the Pi runners directly, use [adapters/pi](adapters/pi/README.md) from a repository checkout. Set the runner directory to `$root/adapters/pi` for `review.py` and `arena.py`. This optional adapter is outside the distributed skills. Select it explicitly to run isolated Pi processes. Ordinary requests do not start another CLI automatically.
- For Pi outline review, replace `--inputs plan.md` with `--inputs review-outline.md --request request.md`. Keep the work log private. Omit `--request` on source-only rechecks.

## Examples

Invoke `mats-mode` using your environment's syntax, then give the request.

> このメールを起点に、案内に使える既存資料と導入時の注意点を調べて。調査のみ。

Starting from the specified email or chat, it traces back to the originals and, depending on the goal, searches Enterprise Search, Slack, public documents, and similar cases in technical blogs. If you specify a scope such as 「添付だけ」 or 「公開情報だけ」, it stays within that scope.

> 試験記録.md をもとに、部長会で次の試験を承認するか決めるための資料を4枚で作って。社内用。

During production, slides are checked with locally rendered images, and the finished version is delivered as a Google Slides URL. If you want a different format, specify it. If you specify 「ローカルで完成まで」, nothing is sent to Google, and by default the result is delivered as HTML.

When reopening an older deck with [Kumu 0.11.4](https://github.com/mats16/kumu/releases/tag/v0.11.4), re-render cards that specify both `"shape":"round-rectangle"` and `accentBar`. The strip now follows the corners. Check for duplicate strips if the deck used a separate shape as a workaround. See [Slide composition](skills/mats-design/composition.md).

> 同じ資料の判定ページを Arena で3案競わせて、他案の良い部分も採用版に取り込んで。

[Arena](skills/mats-mode/pipelines/arena.md) compares proposals under the same conditions only when requested. By default it compares three versions of the slide most important to the decision. Keep candidate work and adoption records out of the distribution. For rendered proposals, allow for a draft and a visual revision per candidate, plus independent judging when available.

> 4枚の構成はそのままに、全編の見せ方を3案競わせて。同じ型に収束したら1案だけ再挑戦してよい。

Choose among Story, which competes on structure, Design, which competes on presentation, and Full, which competes on both. Strategies are not tied to models and are chosen by goal from analysis, diagram, decision, narrative, and editorial. Candidates that meet accuracy and readability are compared per page and across the whole deck. A retry with a different strategy happens only when one additional candidate is allowed. [Comparison record with the same three models](tests/arena.md)

Publishing or sharing to external services requires a separate request.

## Initial model selection

Run [setup-mstack](skills/setup-mstack/SKILL.md) to check available capabilities and propose role assignments. Saving preferences requires confirmation. Without preferences the current model and the standard budget apply where supported.

> 標準予算で、初見読者だけ親と別のモデルにしたい。候補を見せて。

> 全編を競わせるときの候補を3モデル、審査役を別に1モデル提案して。まだ保存しないで。

For competitions, models are chosen in this order. Models specified this time, then the saved candidate list, then the running parent. If a saved list exists, its length is the default count. Settings alone do not start a competition.

The [Model selection guide](skills/mats-mode/models.md) is the entry point for choosing models by role, where settings are saved, and how to clear them. The parent is chosen at launch, and reviews use the saved settings.

## How a project proceeds

[mats-mode](skills/mats-mode/SKILL.md) decides where work starts and when it ends based on the type of request and the audience.

| Request | Procedure to open | Where it ends |
|---|---|---|
| Research only or additional research | [Evidence](skills/mats-evidence/SKILL.md) | Returns conclusions and sources, research scope, and unverified points. Does not create or update materials |
| New material or outline consultation | [Completing a project](skills/mats-mode/playbooks/produce.md) | The requested stage. If only an outline is requested, nothing is rendered |
| Continuation, questions, or revisions | [Resuming mid-way and post-delivery changes](skills/mats-mode/playbooks/revise.md) | If asked for reasons, answer only. If correcting, also verify affected areas |
| Critique or finishing | [Verification and handoff](skills/mats-mode/playbooks/deliver.md) | For critique, stop at findings. For production, continue through re-output and reflection |
| Revisiting the approach | [Reflection](skills/reflect/SKILL.md) | Separates one-off fixes from improvements that also work in other projects |

The parent confirms the request, sets direction, makes adoption decisions, integrates, and checks the finished product. Routine research, outline creation, prototyping and production, revisions, and rendering and inspection are, as a rule, delegated to workers. If delegation is prohibited or cannot run, the parent records the reason and does the work within the permitted scope.

Following [pstack's agents](https://github.com/cursor/plugins/tree/main/pstack/agents), the parent passes the [shared instructions](skills/mats-mode/agents/mats-agent.md) and the [editing reviewer](skills/mats-mode/agents/mats-trim.md) as prompts. The editing reviewer points out sentences that duplicate the diagrams and keeps conditions and caveats. The parent decides on deletions. The [division-of-labor rules](skills/mats-mode/worker.md) separate the information given to each role so that the expected answer is not revealed to first-time readers.

For new materials, read `mats-brief` first even in batch runs. In Arena, finalize the rubric after outline review, keep it from candidates, and judge using the original criteria.

## How work order is decided

[Project briefing](skills/mats-brief/SKILL.md) organizes the type of material, audience, question, and action after reading. For new materials where the audience or use is unspecified, check the source text, present one proposal, and wait for a reply. Do not re-ask about items already specified. If the decision is delegated or a batch run is explicitly requested, record assumptions and proceed. The agent chooses the order and parallelization of [research](skills/mats-evidence/SKILL.md) and prototyping. For example, it can check the source text while waiting for an answer, and test diagram readability while the outline is being reviewed.

## Pipelines

In [Slide production](skills/mats-mode/pipelines/slides.md), the initial review of a new deck uses six roles when authorized and available, two outline roles first and four roles after rendering (first-time reader, audience, editing reviewer, source reviewer). Re-review is, as a rule, one round per stage, for the affected roles only. If there are only optional findings, the parent's check closes it out. The standard budget requests the parent's model at medium for the first-time reader and audience and low for the other reviewers. Check actual settings against the host's execution records where available. If not delegating, record it as a self-check.

## Principles (decision principles)

- [Separate information by distribution](skills/principle-separate-audiences/SKILL.md) — decide how to handle remarks, sources, and signatures.
- [Start from the reader's question](skills/principle-reader-first/SKILL.md) — when creating new material or changing the audience, decide the judgment or action after reading.
- [Assert only within the evidence](skills/principle-bound-claims/SKILL.md) — when observation and inference mix in proposals or research, decide how strong a claim is.
- [Check what the numbers mean](skills/principle-explain-the-number/SKILL.md) — when showing rates, differences, rankings, or pass/fail, verify denominators and boundaries.
- [Show relationships in diagrams](skills/principle-show-relationships/SKILL.md) — choose the representation when turning mechanisms, structures, trends, or comparisons into diagrams and tables.
- [Verify with the finished product](skills/principle-verify-the-result/SKILL.md) — before delivery and after revisions, verify in the format the reader actually receives.

## Playbooks (procedures by goal)

- [Explain an article or talk](skills/mats-mode/playbooks/article.md) — connect a single source text or social media link to the reader's practice.
- [Seek approval](skills/mats-mode/playbooks/decision.md) — decide whether to adopt a proposal and how far to proceed
- [Compare under the same conditions](skills/mats-mode/playbooks/comparison.md) — understand differences between options or verification results
- [Follow one example to the end](skills/mats-mode/playbooks/explain.md) — understand a mechanism and reproduce the steps
- [Make an executable plan](skills/mats-mode/playbooks/plan.md) — decide how to run an initiative or organize a hands-on session

## Skills (entry points by stage)

| Entry point | When to use |
|---|---|
| [setup-mstack](skills/setup-mstack/SKILL.md) | Check, change, or clear models and reasoning budget |
| [mats-mode](skills/mats-mode/SKILL.md) | Clarify the goal and choose an approach among decision, comparison, explanation, and plan |
| [mats-brief](skills/mats-brief/SKILL.md) | Organize previous decisions, the target audience, and available materials |
| [mats-prototype](skills/mats-prototype/SKILL.md) | Actually draw representative pages and choose by the reader's question |
| [mats-reader](skills/mats-reader/SKILL.md) | Reconstruct judgments and misreadings from the distribution alone |
| [reflect](skills/reflect/SKILL.md) | Determine the cause of feedback and where to address it next time |
| [mats-evidence](skills/mats-evidence/SKILL.md) | Check only original sources, calculations, and sharing scope |
| [mats-story](skills/mats-story/SKILL.md) | Revise outlines and Japanese text |
| [mats-design](skills/mats-design/SKILL.md) | Choose diagrams and tables, JSON and CSS, and render |
| [mats-japanese](skills/mats-japanese/SKILL.md) | Read through and revise Japanese, translations, and notation |
| [mats-diagram](skills/mats-diagram/SKILL.md) | Decide diagram types and the flow across all pages |
| [mats-review](skills/mats-review/SKILL.md) | Inspect existing materials without editing |

The preparation, outline cross-checking, three representative slides for long decks, and overall inspection from [ai-desktools](https://github.com/mats16/ai-desktools/tree/8e99259) were split, as in [Cursor pstack](https://github.com/cursor/plugins/tree/48669ee/pstack), into entry points and specialist skills that also work standalone. From the old recipes in Documents, decision criteria for customer-facing information management, executive decisions, diagrams, technical explanations, model evaluation, planning, hands-on sessions, and more were incorporated. Decision criteria are written directly in principles, working methods in specialist skills, and goal-specific progression in playbooks. No external catalog registration or loading is required.

The working plan.md records how the work maps to the request and the verification results. Select files for distribution individually. Skills are instructions for agents, not an execution engine that enforces stages.

## Where the workflow comes from

Following [automate-me](https://github.com/cursor/plugins/blob/48669ee/pstack/skills/automate-me/SKILL.md), the working decisions are organized by [which feedback they came from](tests/conventions.md). To update the workflow, ask like this, for example.

> 今回の指摘のうち、別の案件でも繰り返したものと、今回限りのものを分けて。変更は提案まで。

For **self-improvement**, use `$mstack:reflect` in Codex, `/mstack:reflect` in Claude Code, and `/skill:reflect` in Pi. Normal production ends with records inside the project. After reviewing the improvement proposals, follow up with something like 「案1だけ承認。編集先は `~/Projects/mstack`。変更前後を比較し、失敗例が直り反例も通った場合だけ反映して」. Proposals that cannot be evaluated are put on hold, and the installed cache is not changed.

## Rerunning under the same conditions

The following host, model and trace requirements are for reproducible verification only. After changing prompts, verify the updated checkout by creating a new deck in **Pi with Claude Opus 5.5** (`isaac/system.ai.claude-opus-5-5`) **at medium thinking**. Use these settings for the parent and any hands-on workers. Independent reviewers use the [role-specific settings](skills/mats-mode/pipelines/slides.md). Inspect the rendered slides and the final viewing version, then record the host, model, thinking level and results.

Run the following in this folder. Model usage fees apply. Logs include inputs and tool outputs, so use fictional examples and do not share them.

```sh
set -e
root="$PWD"
work=$(mktemp -d)
cd "$work"
kumu skills --out "$work/kumu"
for i in A B; do
  mkdir "$i"
  (cd "$i" && KUMU_HOME="$PWD/home" pi -ne --no-mcp -nc -ns -np --skill "$root/skills" \
    --model isaac/system.ai.claude-opus-5-5 --thinking medium --no-session --mode json \
    -p "/skill:mats-mode $(cat "$root/tests/brief.md") 確認不要の一括実行。作業はカレント内のみ。Kumu 例は ../kumu/kumu-slides/examples を参照可。外部アクセス・委任なし。ローカルHTMLは viewer/index.html に出力。検証ログ用に、最初に mats-brief/SKILL.md を read で開き、構成前の担当スキルはそれぞれ read で全体を読み、plan.md の最初の操作より先に完了すること。各手順書・スキルは必要な段階で個別に read を使用して開き、修正後には reflect/SKILL.md を read で開くこと。" > "../$i.log")
done
python3 "$root/tests/check.py" A B
```

Run the check against the same checkout that produced the logs. For the direct trial above, the parent reads mats-evidence, mats-diagram and mats-japanese before the first plan.md operation. The checker matches each successful Pi read to the full skill file. All three names must appear in the work plan and stay out of slide content and notes.

### Checking a delegated Pi trial

Use a fresh folder and the same parent command. Replace the final Japanese instruction after the brief with the following request.

> 確認不要の一括実行。作業はカレント内だけ。Kumu 例は ../kumu/kumu-slides/examples を参照可。外部調査・公開なし。最初に mats-brief/SKILL.md を read で開き、検証用に $root/adapters/pi/README.md を明示的に使用。Pi trial の手順で調査と構成は兼任、制作は別の担当に委任。親と同じモデル・medium で実作業を行い、各ログを保存。最終 HTML は viewer に出力。

Replace the final checker command with `python3 "$root/tests/check.py" --delegated A B`. This requires both an outline worker and a production worker in each trial. Add `--require-worker research`, `--require-worker fix`, `--require-worker fix2` or `--require-worker final` only when the trial explicitly requires those separate workers. Without role flags, the checker validates the traces it finds and permits direct runs.

Follow the [worker logging instructions](adapters/pi/README.md). Keep the parent log next to the trial directory and worker JSONL files inside its logs/ directory. Run each worker in a separate foreground shell call with a literal redirect such as `> logs/outline.jsonl`. The checker matches the launch, working directory, time window, model and completion of each worker. It never executes commands from logs.

The parent can initialize plan.md with the brief. The outline worker can read it before loading the assigned skills. The first write or edit to the outline or work plan is the deadline. With separate research, the research worker reads mats-evidence before writing research.md. The outline worker reads the other two skills before writing outline.md. Reviewers cannot satisfy an author's reads. Inspect decisions and skip reasons manually. Use only fictional inputs and keep all traces private.

Finally, look at the images from the perspectives in the [Verification record](tests/results.md). Automated checks cover model settings, traces of stages, deliverables, key terms, and lint, and do not judge reader understanding or the meaning of numbers.

### Checking native delegation

Load the local plugin in a clean project and use the same [fictional brief](tests/brief.md) with native delegation enabled. Request separate outline and production workers, local HTML and a project log. Leave role selection, reading order and review instructions to the skills. For the baseline settings see the [verification record](tests/results.md). Keep raw traces private.

1. Match launch arguments to each worker's actual model, effort and completion where visible. Mark unknowns explicitly. Count successful replacements separately from failed launches.
2. Compare the author's returned file contents with the assigned guides before the first outline write. Check that the recorded decisions appear in the outline. Repeat for production and fixes.
3. Compare each reviewer's permitted inputs with the actual tool results. If only part of a file is permitted, supply a separate excerpt. For an opening-only observation, require the first image result, a recorded sentence and then the request for page 2, in that order. A single batch of images supports only a whole-deck review.
4. Where applicable, trace an accepted finding to the revised image and a rejected one to the original brief. Inspect the rechecks and the exported viewer.

## Checking without run costs

`python3 tests/packaging.py` checks the distribution definitions for the three hosts and the skills' reference targets. `python3 tests/catalog.py` detects paths to principles and playbooks, broken links, and renewed dependence on external rules. `python3 tests/pipeline.py` requires Kumu on PATH for flat and nested deck scans. It uses a stand-in for Pi to check role-specific settings, competition repair and reruns, that original sources are not given to the first-time reader, audience, or editing reviewer, that failures are not treated as successes, that records are not overwritten, and that duplicate article sources can be detected.

## License

[MIT](LICENSE)
