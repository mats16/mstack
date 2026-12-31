# Model selection

By default, select the parent’s model for each role. To try a different reading, change only the first-time reader. Even without changing the model, don't give the first-time reader the source material or the conversation. Settings don't double as permission to delegate or to send input externally.

| Role (config key) | Selection criteria | Economy `small` | Standard `medium` | Thorough `large` |
|---|---|---|---|---|
| Parent `parent` | Japanese structure, tool use, render checks. | low | medium | high |
| Outline `plan` | Check the request and the outline against each other for gaps. Text-only is fine | low | low | medium |
| Source reviewer `sources` | Check figures and caveats against the original text and diagrams. Used in both stages | low | low | medium |
| First-time reader `reader` | Reconstruct the conclusion and misreadings from all page images. May be compared against a candidate other than the parent | low | medium | high |
| Audience `audience` | Reproduce the decision from only the role, background knowledge, and images | low | medium | high |
| Editing reviewer `trim` | Look for explanations that can be cut from the distribution version | low | low | medium |
| Arena `arena` | Ordered list of models that solve the same task (2 or more, duplicates allowed). Keep comparison conditions equal | low | medium | high |
| Arena judge `judge` | Choose from anonymized images of all entries and the scoring sheet. Ideally from a different model family than production. Uses a separate context from the first-time reader | low | medium | high |

As a guideline, use economy for short fixes, standard for normal production, and thorough for decision materials that cross-check multiple sources of evidence. The budget is a guideline for reasoning effort, not a cost cap or a change in the number of reviews. Workers doing the actual work generally use the same model and thinking level as the parent. When available, the first slide review uses two outline roles and four rendered roles. Recheck only affected roles.

## Applying preferences

Use explicit choices for this run first, then compatible saved preferences, then the current model and standard budget. No setup is required. The parent stays on the model selected at launch. A saved parent is a recommendation for the next session.

Use exact model identifiers accepted by the current environment. Check tool access for authors, image support for visual work and enough context for the inputs. Apply reasoning levels only where supported. If a requested model, effort or input restriction cannot be honored, report the limitation before dispatch. Do not silently substitute models, contact another provider or send inputs to an unapproved destination. If there is no model selector and no required model, use the available worker and disclose the limitation.

Set the model in the delegation tool’s model field on every launch, including rechecks. Use the supported identifier or family alias for the chosen model. Omitting the field can select a different model. Set effort separately where possible. Distinguish requested settings from those confirmed by runtime metadata. Record unobservable values as unverified. If a required setting differs, repeat the affected work with the correct setting or report the gap.

[Arena](pipelines/arena.md) runs only on request. Use the ordered candidate list for this run, then a compatible saved list, otherwise independent runs of the parent model. Preserve duplicates. Use three candidates by default without a list. Resolve conflicts between the requested count and list before starting. Budget for one generation and one visual revision per rendered candidate, plus one independent judge when permitted.

## Saving preferences

[Setup](../setup-mstack/SKILL.md) can save optional user preferences in `$XDG_CONFIG_HOME/mstack/models.json`, defaulting to `~/.config/mstack/models.json`. The file is a JSON object. Use `budget` for `small`, `medium` or `large`, role keys from the table for exact model IDs, and `arena` for an ordered list of at least two IDs. An omitted role selects the running model as the preference to pass at launch. An empty object restores defaults. Keep existing settings intact when the current environment cannot verify them.
