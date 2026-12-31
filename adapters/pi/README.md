# Optional Pi adapter

Use this guide only when explicitly running the adapter from a checkout. The distributed skills do not require Pi. Check `pi --version`, `python3 --version` and `kumu --version`. For role settings follow the [shared setup](../../skills/setup-mstack/SKILL.md). Use provider-qualified IDs for this adapter, including any saved assignments. Use only compatible assignments.

Join the provider and model from `pi -ne --no-mcp -nc -ns --list-models` with `/`. For reasoning settings, choose candidates with thinking set to yes, and for every role except outline, images set to yes as well. Also confirm that the context fits the source material and all pages. The list doesn't guarantee that calls will actually succeed or that each level is supported.

## Using saved settings

If you passed a short name or a partially matching name to `review.py --model`, replace it with the full ID in `provider/model` format shown by `pi --list-models`. Even if there are multiple candidates, none is selected automatically.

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

[Arena](../../skills/mats-mode/pipelines/arena.md) launches only for explicitly requested competitions. This run's `--models` overrides the entire saved `arena`, and if neither exists, the running parent generates the specified number of entries (default 3) independently. If the saved list and the specified number differ, don't truncate or extend the list on your own. Confirm the list to use for this run. `judge` likewise uses this run's `--model`, then the saved value, then the running parent. On top of the usual 6 calls, each entry gets image self-revision with the same model and reasoning level as its generation (2 calls per entry in total), plus one independent judging call. With `--no-self-review`, it's 1 generation call per entry. Additional entries are counted the same way. Settings alone don't change the normal number of reviews, but costs vary with the model and reasoning effort.

For the [two-stage review](../../skills/mats-mode/pipelines/slides.md), pass the actual parent ID to `--parent-model`. If no per-role value is saved, that ID is used, and if no budget is saved, standard is used. To set the model for all reviews for this run only, use `--model` instead. Setting changes take effect from the next review launch.

## Running a verification trial

For trace checks, first open `mats-brief/SKILL.md` using `read`. Open each guide with a separate `read` at the relevant step, including `reflect/SKILL.md` after fixes. Include these tracing requirements in the worker assignments. The [trial checker](../../tests/check.py) verifies the full text of the assigned pre-outline skills in the authors’ read results.

Use foreground commands. Only batch independent calls. Check each result before starting dependent work in a later turn. Set a sufficient timeout and never use sleep to synchronize calls.

## Hands-on work

Delegate required connections to workers permitted to use them. The child Pi below cannot use MCP or extensions. For routes only the parent can access, the parent retrieves material at the worker's request and passes only shareable excerpts and their origins.

If there is no dedicated delegation tool, launch a separate Pi in the foreground. For MODEL and LEVEL, explicit values take precedence, otherwise use the parent's settings. MODE is the absolute path of the `skills/mats-mode` directory in the same checkout. TASK contains the assigned [worker row](../../skills/mats-mode/worker.md), the entry point's absolute path, required inputs and boundaries, and completion criteria. Restrict the working directory to the project and specify only permitted materials.

```sh
pi -ne --no-mcp -nc -ns -np --no-session --model "$MODEL" --thinking "$LEVEL" \
  --append-system-prompt "$(cat "$MODE/agents/mats-agent.md")" -p "$TASK"
```

For a Pi trial requesting worker traces, add `--mode json` and redirect each foreground run to its own file under `logs/`. Use `outline.jsonl` for the outline author (including combined research), `research.jsonl` only for separate research, `produce.jsonl` for production, `fix.jsonl`, `fix2.jsonl`, etc. for revisions, and `final.jsonl` if final export is delegated separately. Use a literal output path such as `> logs/outline.jsonl`. Keep the project directory as the working directory. Have the author use `write` or `edit` for outline.md (research.md for separate findings), then update plan.md. Check the exit status and extract the final assistant reply from each log. Keep traces private and outside the distributed material.

This is for hands-on work with tool access. Independent reviews and competing drafts follow each pipeline's input restrictions and execution method.

Do not report checks that could not be run as successes. A worker finishing does not mean the whole deck is complete.

## Independent reviews

For [slide reviews](../../skills/mats-mode/pipelines/slides.md), set P to the absolute path of this checkout’s `adapters/pi` directory and MODEL to the running parent's exact provider/model ID. Python 3 runs each reviewer in a separate tool-free Pi process. Use only permitted files. Never attach a whole project directory. The commands below are separate calls at the relevant stage.

Following the [model selection guide](../../skills/mats-mode/models.md), normally use `--parent-model` to apply per-role settings. Switch to `--model` only when explicitly told to use the same model for all roles this time. Both use the saved reasoning budget.

For the source reviewer, at the outline, post-render and recheck stages alike, specify `--distribution 顧客向け` for customer distribution and `--distribution 社内向け` for internal sharing. Omit it for other uses.

For outline review, prepare two separate excerpts. Put only the proposed pages in `review-outline.md` and only the request and agreements in `request.md`. Never attach the working log or a combined outline with internal notes. Both reviewers get the outline. Only plan gets `--request` (required even on a plan-only recheck). Only sources gets `--sources` (omit `--request` for a sources-only recheck).

For the first run, use Bash and, after rendering, list in an array every image checked against the slide order and count in deck.json. Below is a three-slide example. Use the same shell array for additional reviews, and do not re-collect images by filename order.

```bash
python3 "$P/review.py" plan --distribution 顧客向け --parent-model "$MODEL" --out agents/plan-1 --inputs review-outline.md --request request.md --sources source/article.md source/figure.png
images=(preview/p1.webp preview/p2.webp preview/p3.webp)
python3 "$P/review.py" deck --distribution 顧客向け --audience "顧客側の倉庫の現場責任者。現行の検品手順は知っている" --parent-model "$MODEL" --out agents/deck-1 --inputs "${images[@]}" --sources source/article.md source/figure.png
```

For additional audiences, request only the audience role. Change the attributes and output directory for each role.

```bash
: "${images[0]:?初回の確認済み画像配列が必要です}"
python3 "$P/review.py" deck --recheck audience --audience "${AUDIENCE:?立場を指定}" --parent-model "$MODEL" --out agents/audience-2 --inputs "${images[@]}"
```

Use --audience for the agreed profile. Omit it only if both role and distribution are unknown. Run only the applicable recheck below, with the revised images in verified order.

```bash
images=(revised/p1.webp revised/p2.webp revised/p3.webp)
python3 "$P/review.py" deck --recheck reader --parent-model "$MODEL" --out agents/deck-2 --inputs "${images[@]}"
python3 "$P/review.py" deck --recheck reader sources --distribution 顧客向け --parent-model "$MODEL" --out agents/deck-2b --inputs "${images[@]}" --sources source/article.md source/figure.png
```

Use a new output directory for every call. Check the exit code without piping it away, then check each requested role's response. The runner parallelizes the selected roles internally.

For competitions only, follow [Pi Arena](arena.md).
