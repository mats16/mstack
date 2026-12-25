# Model selection in Pi

Start by choosing only the parent, and run the other roles on the same model as the parent. To try a different reading, change only the first-time reader. Even without changing the model, don't give the first-time reader the source material or the conversation. Settings don't double as permission to delegate or to send input externally.

| Role (config key) | Selection criteria | Economy `small` | Standard `medium` | Thorough `large` |
|---|---|---|---|---|
| Parent `parent` | Japanese structure, tool use, render checks. The existing trial example is Opus 5.5 | low | medium | high |
| Outline `plan` | Check the request and the outline against each other for gaps. Text-only is fine | low | low | medium |
| Source reviewer `sources` | Check figures and caveats against the original text and diagrams. Used in both stages | low | low | medium |
| First-time reader `reader` | Reconstruct the conclusion and misreadings from all page images. May be compared against a candidate other than the parent | low | medium | high |
| Audience `audience` | Reproduce the decision from only the role, background knowledge, and images | low | medium | high |
| Editing reviewer `trim` | Look for explanations that can be cut from the distribution version | low | low | medium |
| Arena `arena` | Ordered list of models that solve the same task (2 or more, duplicates allowed). Keep comparison conditions equal | low | medium | high |
| Arena judge `judge` | Choose from anonymized images of all entries and the scoring sheet. Ideally from a different model family than production. Uses a separate context from the first-time reader | low | medium | high |

As a guideline, use economy for short fixes, standard for normal production, and thorough for decision materials that cross-check multiple sources of evidence. The budget is a guideline for reasoning effort, not a cost cap or a change in the number of reviews. Workers doing the actual work generally use the same model and thinking level as the parent. Separately, independent review makes 6 calls the first time, and a recheck adds calls only for the roles selected with `--recheck`.

For example, for a proposal to the executive committee, set the parent and source reviewer to Opus 5.5 and switch only the first-time reader to Sonnet 5.5 to test whether the approval scope and stop conditions can be reconstructed from the images. To compare differences even in writing habits, choose a model from another family, such as GPT-6.1 Sol, for the first-time reader. Both are candidate examples, not a performance ranking. Compare the number of misreadings found, false flags, and time taken on the same images before adopting one for regular use.

Join the provider and model from `pi -ne --no-mcp -nc -ns --list-models` with `/`. For reasoning settings, choose candidates with thinking set to yes, and for every role except outline, images set to yes as well. Also confirm that the context fits the source material and all pages. The list doesn't guarantee that calls will actually succeed or that each level is supported.

## Saving and applying

If you passed a short name or a partially matching name to `review.py --model`, replace it with the full ID in `provider/model` format shown by `pi --list-models`. Even if there are multiple candidates, none is selected automatically.

Only when it can't be resolved locally, Arena's schema repair adds at most one call each for the first draft and the revision, using the same model and reasoning level as the candidate. With `--no-self-review`, model repair is skipped too. Rerunning a failed slot incurs the normal generation and revision costs for that slot only.

`/skill:setup-mstack` saves settings per user to `~/.config/mstack/models.json`. If `XDG_CONFIG_HOME` is set, the file is `mstack/models.json` under it. Every field is optional. `/skill:setup-mstack 初見役を親と同じに戻して` clears only `reader`. Use the example only if these IDs appear in the list.

```json
{
  "budget": "medium",
  "parent": "isaac/system.ai.claude-opus-5-5",
  "reader": "isaac/system.ai.claude-sonnet-5-5",
  "arena": ["isaac/system.ai.claude-opus-5-5", "isaac/system.ai.gpt-6-1-sol", "isaac/system.ai.gpt-6-2-sol"],
  "judge": "isaac/system.ai.gemini-3-8-flash"
}
```

For the parent, the selection at launch takes precedence. Saved values are recommendations for the next launch and don't switch a running Pi. With the example above, in a project where it's installed, launch with `pi --model isaac/system.ai.claude-opus-5-5 --thinking medium`. If no parent value is saved, the current model is used. Standalone skills also run on the current parent.

[Arena](pipelines/arena.md) launches only for explicitly requested competitions. This run's `--models` overrides the entire saved `arena`, and if neither exists, the running parent generates the specified number of entries (default 3) independently. If the saved list and the specified number differ, don't truncate or extend the list on your own. Confirm the list to use for this run. `judge` likewise uses this run's `--model`, then the saved value, then the running parent. On top of the usual 6 calls, each entry gets image self-revision with the same model and reasoning level as its generation (2 calls per entry in total), plus one independent judging call. With `--no-self-review`, it's 1 generation call per entry. Additional entries are counted the same way. Settings alone don't change the normal number of reviews, but costs vary with the model and reasoning effort.

For the [two-stage review](pipelines/slides.md), pass the actual parent ID to `--parent-model`. If no per-role value is saved, that ID is used, and if no budget is saved, standard is used. To set the model for all reviews for this run only, use `--model` instead. Setting changes take effect from the next review launch. When splitting work directly on the host, use the same table, and if a model can't be specified, report that step as not performed.
