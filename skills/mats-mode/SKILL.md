---
name: mats-mode
description: "Use mats-mode to research a question, create Japanese materials, or review the usual production workflow."
disable-model-invocation: true
---
# mats-mode

Write materials in Japanese unless the requester specifies another language.

The parent confirms the request and sets the direction. Before assigning research or planning, open the [worker instructions](worker.md) and [model settings](models.md). Set the chosen model explicitly on each launch where supported, even when matching the parent. Never infer a worker’s actual model from the parent. If delegation is unavailable or prohibited, perform the permitted work directly and record the limitation. The parent tracks progress, decides what to accept, integrates the work, verifies it, and reports the results. A child called as a worker executes only the assigned scope and does not re-delegate. Links are relative to this file. Before each decision, open the full text of the procedure in use and the applicable principles. When asked for a list, give names, purposes, and references, then stop.

## First reply for a new document

For a new document, first open the full text of [Project brief](../mats-brief/SKILL.md). Do not skip it even when the audience and purpose are already specified, in batch runs, or in Arena. "No confirmation needed" means skipping questions, not skipping the project brief. Confirm the document type, audience, question, and post-reading action before moving on to the outline.

If the audience or purpose is unspecified, follow [Project brief](../mats-brief/SKILL.md). Once the subject is identified, propose one recommended outline and wait for a reply. This also applies to requests consisting only of a URL and 「解説スライドを作って」. If there is no dedicated question tool, ask in the conversation. Handling of delegated judgment and explicitly declared batch runs also follows Project brief.

## Before drafting a new slide outline

Once the brief allows outlining, put the selected playbook’s steps and the checks below on the internal task list. Keep the step numbers or headings. Assign each check to the person doing the work, including the parent when working directly. A single slide or a single supplied source still needs these checks.

| When | Who reads what before drafting the outline | Decision to record |
|---|---|---|
| Checking sources for the slides | Researcher reads [Evidence](../mats-evidence/SKILL.md) | Which claims or calculations the permitted sources support |
| Planning any slide sequence | Outline author reads [Diagrams](../mats-diagram/SKILL.md) | Which visual best answers the reader’s question |
| Writing, translating or revising Japanese slide copy | Outline author reads [Japanese](../mats-japanese/SKILL.md) | Which heading or label to use and why |

The parent may record the brief and assignments in plan.md before delegation. The author must finish the assigned reads before writing any outline content, including in plan.md. A separate researcher must finish the evidence read before handing off findings. Read each applicable file in full from this checkout once per working context. If the output is truncated, continue from the last line until the file is complete. A missing read blocks the dependent step. A later reviewer cannot do it for the author.

Keep the checklist in the existing work plan. For each applicable check, pair the skill name with the concrete choice it informed. Keep inapplicable steps with a one-line `skip: <reason>`. Only cite skills actually read by the responsible author. Keep this record out of the distributed slides and notes.

## What to do first

- For initial setup or budget changes, go to [Setup](../setup-mstack/SKILL.md). Before delegating, follow the [worker instructions](worker.md) and [model selection guide](models.md). Explicit choices for this run take precedence.
- For research only (including follow-up research), the parent passes the question and scope to a research worker. No confirmation of the document's audience or purpose is needed. The worker opens [Evidence](../mats-evidence/SKILL.md), first reads one original for each relevant channel (internal documents, Slack replies, official first announcements, follow-up announcements, technical blogs), then digs into remaining questions and exceptions. If the research spans multiple channels, open [Before finishing research](../mats-evidence/check.md) right before answering or outlining, regardless of how many items were retrieved, and fill any gaps. The worker returns conclusions, relevant passages, the scope searched, and what blocked retrieval along with its impact, and the parent cross-checks and answers. Do not proceed to outlining, production, updating existing documents, or production review.
- For new documents and outline proposals, open [Complete the project](playbooks/produce.md) and proceed to the requested stage.
- For continuations, questions about existing documents, feedback, or audience changes, use [Resuming and post-delivery changes](playbooks/revise.md) to decide where to return.
- For review only, go as far as cross-checking in [Verification and handoff](playbooks/deliver.md). Start improvement discussions and mode updates from [Reflection](../reflect/SKILL.md).

## Checks before finishing

For requests through completion, the parent opens [Verification and handoff](playbooks/deliver.md) and [Review](../mats-review/SKILL.md) when the first draft arrives, before starting independent review of the draft. After the final fixes and recheck, open [Reflection](../reflect/SKILL.md) and record what changed. Reading ahead does not satisfy these stage checks. Reopen any guide read early, even for a short document. Finally, confirm in the work log how each finding was addressed and rechecked, and what to carry forward. For question-only, outline-only, or review-only requests, do not go further.

## Judgment and autonomy

Check the latest explicit instructions first, then project-specific decisions, then playbooks, then shared principles. When a rule contradicts measurements, explain how you are handling it and give the evidence. Order steps by their dependencies. While waiting for a reply, you may proceed with research or prototypes that will be useful whatever the answer. Compare presentation options you can try using actual artifacts. Limit external publishing or sending to the scope explicitly requested.

## Pipelines (production and verification)

For new work or revisions, if asked for competing versions of the same slide, such as 「Arena」 or 「複数案を競わせて」, open [Arena](pipelines/arena.md) before fixing the outline. Split strategies to match the playbook and decide whether to compete on outline, expression, or both. Do not launch it for a mere request for multiple slides. Do not change the stopping point for outline-only or critique-only requests.

For new slides through completion, run the [two-stage review](pipelines/slides.md) at the outline stage and after rendering. Decisions on text and figures are completed within this package. Use Kumu CLI for production and output. During production, check with locally rendered images, and unless another format or local-only delivery is specified, [deliver the final version in Google Slides](playbooks/deliver.md).

## Division of labor

When permitted and supported, even for short requests or revisions, delegate research, outline proposals, prototypes, production, fixes, and rendering to children. Independent reviews do not count as delegated creation. Answer questions that can be answered from the conversation alone directly. If delegation is prohibited, input is not permitted, or the means of execution is unavailable, record the reason and have the parent act within the permitted scope. Do not pass conversation history to first-time readers. Run only independent work in parallel. When a specified model or role is unavailable, report the scope actually executed. Do not count self-checks as independent reviews.

## Principles (guiding judgment)

- [Separate information by distribution](../principle-separate-audiences/SKILL.md) — Decide how to handle statements, sources, and signatures.
- [Start from the reader's question](../principle-reader-first/SKILL.md) — For new documents and audience changes, decide what the reader will judge or do after reading.
- [Claim only within the evidence](../principle-bound-claims/SKILL.md) — Set the strength of claims when observation and inference mix in proposals or research.
- [Check what the number means](../principle-explain-the-number/SKILL.md) — When showing rates, differences, rankings, or pass/fail results, recheck denominators and boundaries.
- [Show relationships visually](../principle-show-relationships/SKILL.md) — Choose the representation when turning mechanisms, structures, trends, or comparisons into figures.
- [Verify with the finished product](../principle-verify-the-result/SKILL.md) — Before delivery and after fixes, verify in the format the reader actually receives.

## Playbooks (procedures by purpose)

- [Explain an article or talk](playbooks/article.md) — Connect a single source or social media link to the reader's practice.
- [Request approval](playbooks/decision.md) — Decide whether to adopt a proposal or how far to proceed
- [Compare under the same conditions](playbooks/comparison.md) — Understand differences between options or verification results
- [Follow one example to the end](playbooks/explain.md) — Understand a mechanism and reproduce the operations
- [Make an executable plan](playbooks/plan.md) — Decide how to carry out an initiative or organize a hands-on session

When several apply, prioritize what the reader does last. If approval is sought on the basis of a comparison, use decision. If the reader only needs to know the differences, use comparison. Open one main playbook and reflect its steps and completion criteria in the work plan.
