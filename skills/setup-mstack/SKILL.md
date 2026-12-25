---
name: setup-mstack
description: "Use when performing initial setup of mstack in Pi, selecting models, changing per-role settings, adjusting the reasoning budget, or checking or removing settings."
---
# mstack setup

1. Open the [model selection guide](../mats-mode/models.md). Check `pi --version`, `python3 --version`, `kumu --version`, and `pi -ne --no-mcp -nc -ns --list-models`. Report missing tools and the affected steps, and do not install anything on your own. If candidates cannot be retrieved, ask the user to provide the list, and do not save unverified IDs. Do not read credentials.
2. If the settings file listed in the guide exists, read it and start from the current budget and each role's assignment. Do not overwrite broken settings or unknown entries. Consult the user instead. If the user only wants a check, return the current state and gaps and stop.
3. If no budget is specified, ask the user to choose 節約 (economy), 標準 (standard), or 精査 (thorough). For the parent, outline, source reviewer, first-time reader, audience, and editing reviewer, in that order, show the current value, the proposed ID or same as parent, the reasoning level, and the rationale. Keep roles that are not specified, and ask for a new choice for anything not in the list or lacking required capabilities. Clearly indicate roles whose input destination changes.
   When using competitive generation, also confirm `arena` (an array of 2 or more IDs, preserving order and duplicates) and `judge` (a single ID) separately. Show that each candidate adds an input destination, and show the number of additional calls. If nothing is specified, keep the existing settings.
4. Show the save location and diff, and wait for agreement to save. If the selection and saving are already explicit, do not ask again. If only proposing, do not write. After agreement, recheck the selected IDs and capabilities against the list, and update only the settings file. To remove settings, delete the target keys, or use `{}` to remove all. Do not rewrite if the contents are unchanged. Do not touch Pi's own settings or project files.
5. Re-read the file and check it against what was agreed, then return the save location, the Pi launch command for next time, the settings that apply to reviews, and the unverified scope. Setup alone does not start material creation or delegation.
