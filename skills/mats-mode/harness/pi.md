# Running mstack in Pi

Use foreground commands. Only batch independent calls. Check each result before starting dependent work in a later turn. Set a sufficient timeout and never use sleep to synchronize calls.

## Hands-on work

Delegate required connections to workers permitted to use them. The child Pi below cannot use MCP or extensions. For routes only the parent can access, the parent retrieves material at the worker's request and passes only shareable excerpts and their origins.

If there is no dedicated delegation tool, launch a separate Pi in the foreground. For MODEL and LEVEL, explicit values take precedence, otherwise use the parent's settings. MODE is the absolute path of the mats-mode directory above harness. TASK contains the worker row above, the entry point's absolute path, required inputs and boundaries, and completion criteria. Restrict the working directory to the project and specify only permitted materials.

```sh
pi -ne --no-mcp -nc -ns -np --no-session --model "$MODEL" --thinking "$LEVEL" \
  --append-system-prompt "$(cat "$MODE/agents/mats-agent.md")" -p "$TASK"
```

For a Pi trial requesting worker traces, add `--mode json` and redirect each foreground run to its own file under `logs/`. Use `outline.jsonl` for the outline author (including combined research), `research.jsonl` only for separate research, `produce.jsonl` for production, `fix.jsonl`, `fix2.jsonl`, etc. for revisions, and `final.jsonl` if final export is delegated separately. Use a literal output path such as `> logs/outline.jsonl`. Keep the project directory as the working directory. Have the author use `write` or `edit` for outline.md (research.md for separate findings), then update plan.md. Check the exit status and extract the final assistant reply from each log. Keep traces private and outside the distributed material.

This is for hands-on work with tool access. Independent reviews and competing drafts follow each pipeline's input restrictions and execution method.

Do not report checks that could not be run as successes. A worker finishing does not mean the whole deck is complete.

## Independent reviews

For [slide reviews](../pipelines/slides.md), set P to the absolute path of mats-mode/pipelines and MODEL to the running parent's exact provider/model ID. Python 3 runs each reviewer in a separate tool-free Pi process. Use only permitted files. Never attach a whole project directory. The commands below are separate calls at the relevant stage.

Following the [model selection guide](../models.md), normally use `--parent-model` to apply per-role settings. Switch to `--model` only when explicitly told to use the same model for all roles this time. Both use the saved reasoning budget.

For the source reviewer, at the outline, post-render and recheck stages alike, specify `--distribution 顧客向け` for customer distribution and `--distribution 社内向け` for internal sharing. Omit it for other uses.

For the first run, use Bash and, after rendering, list in an array every image checked against the slide order and count in deck.json. Below is a three-slide example. Use the same shell array for additional reviews, and do not re-collect images by filename order.

```bash
python3 "$P/review.py" plan --distribution 顧客向け --parent-model "$MODEL" --out agents/plan-1 --inputs plan.md --sources source/article.md source/figure.png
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

For competitions only, follow [Pi Arena](pi-arena.md).
