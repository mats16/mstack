# Shared instructions for workers

The parent divides work by deliverable and dependency. For small jobs, assign research and the outline to one worker. The parent passes the question and where the primary sources are, then checks the returned outline against those sources. Pause once wherever the parent must decide, such as accepting the structure, evaluating a prototype, or running independent review. Only one editor at a time may edit shared files. The parent checks each worker's report against the actual diffs, images, and check results, and passes the next worker only the decisions and references it needs.

## Before dispatch

- Start a fresh context. Set the [chosen model](models.md) explicitly in the launch arguments, including when it matches the parent. Resume only the same author’s own work. Every review and recheck starts fresh.
- Include the full [shared instructions](agents/mats-agent.md) and the assigned row below in the request, with permitted inputs, edit scope and completion criteria. Include the reviewer's role instructions verbatim, especially the [first read](../mats-reader/SKILL.md). Give the reader ordered image paths to open separately when supported. Require a visible opening sentence before requesting page 2, even on rechecks.
- For research, planning, production **and fixes**, name the applicable principles and give absolute paths to them, the [entry point](SKILL.md) and assigned guides. Include the [outline checks](SKILL.md#before-drafting-a-new-slide-outline) for new slides. For fixes include the adopted finding IDs, the specific test for each fix and [verification](../principle-verify-the-result/SKILL.md).

## Before accepting work

Check the actual draft or images against the decisions each author attributes to a guide. Verify completed reads before the dependent work when visible. Record what was observed separately from worker reports, including actual model and effort when exposed. For a missed read, have that author read it and reconsider the affected decisions before proceeding. Keep the result in the existing project log.

For slide production and fixes, ask for a readable render and resolution of lint errors. Leave warning counts and suppression settings out of completion criteria. A clear slide can ship with warnings.

| Worker | What to open and boundaries | What to return |
|---|---|---|
| Research | For new jobs or audience changes, also restore the decisions from [Brief](../mats-brief/SKILL.md). [Evidence](../mats-evidence/SKILL.md), the question, starting points, permitted search scope | Restored decisions (audience, use, etc.), original source and relevant passage for each route, claims, sharing scope, contradictions, routes that could not be retrieved and their impact |
| Outline drafting | [Story](../mats-story/SKILL.md), the assigned checks, the purpose-specific playbook selected by the parent, agreements and evidence | An outline with each slide's question, answer, representation, and source, plus points awaiting decision |
| Outline check | [Story](../mats-story/SKILL.md), the request and the outline | Gaps, unnecessary slides, objections |
| Prototype, production, fixes | [Design](../mats-design/SKILL.md), assigned slides and agreed templates, and for fixes the adopted findings and resolution criteria. Only the one worker designated by the parent edits the shared theme, ledger, and table of contents | Changed slides, lint results, paths to renders and the viewing version, points needing decision |
| First-time reader | [First read](../mats-reader/SKILL.md), distribution images only for slides, or the document alone for text. Does not read the parent's conversation, plan, or expected answers | Understanding at the opening and after reading, relevant slides |
| Audience | [Audience](../mats-review/audience.md), role, background knowledge, and images of all slides only. Does not inherit the conversation | Relevance to themselves, slides that raised questions, judgments and reasons for withholding judgment |
| Source reviewer | [Evidence](../mats-evidence/SKILL.md), distribution category, the outline or images of all slides, and designated primary sources only | Relevant passages, recalculations, distinction between source and proposal, unverified scope |
| Editing reviewer | [Trim decisions](agents/mats-trim.md), distribution images only | Sentences that can be cut and why, diagram fix locations, conditions for keeping |
| Verification | [Review](../mats-review/SKILL.md), the sources or images needed for the assigned perspective | Observations, impact, where it reproduces, unverified scope |

## Execution

Use the current session’s available delegation mechanism and [role settings](models.md). Do not assume another agent program is installed or start one unless explicitly selected. If delegation is unavailable or prohibited, the parent performs the permitted tasks directly and records which roles were self-checked. If only the parent can access a source, pass only permitted excerpts and their origins.

Independent reviewers must have a fresh context with no inherited conversation and access only to the assigned inputs. Disable tools or restrict access to those inputs. If isolation or a required capability is unavailable, report the affected review as unavailable. Never count a self-check as an independent review. Wait for actual completion, verify each result and report which roles finished.
