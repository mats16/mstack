# Shared instructions for workers

The parent divides work by deliverable and dependency. For small jobs, assign research and the outline to one worker. The parent passes the question and where the primary sources are, then checks the returned outline against those sources. Pause once wherever the parent must decide, such as accepting the structure, evaluating a prototype, or running independent review. Only one editor at a time may edit shared files. The parent checks each worker's report against the actual diffs, images, and check results, and passes the next worker only the decisions and references it needs.

For each request, the parent opens a fresh context and passes the full text of the [shared instructions](agents/mats-agent.md), the worker's row, inputs, editing scope, and completion criteria. For research, outline drafting, production, and fixes, also pass the absolute path of this version's [entry point](SKILL.md). For a new slide outline, give the research and outline workers their [assigned checks](SKILL.md#before-drafting-a-new-slide-outline). Have them return the skill and decision or the reason a check did not apply. Resolve missing required reads before accepting the outline. An existing context may continue only when the same worker resumes its own work. Independent reviews always start in a fresh context, even for re-review, and receive the full worker instructions.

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
