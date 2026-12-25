# Compare under the same conditions

**Goal** Understand the differences between options or verification results.

1. Write down the research question and the scope its answer applies to. For first-time readers, show with one example what was scored and how.
2. Compare in the same units, and keep only the columns that answer the question in the table. Move calculation steps that can be read off the table to the working notes.
3. Distinguish tuned settings from defaults. If tuning and scoring used the same sample, performance on unseen data is unverified. Even if the result may be optimistic, do not call it a mathematical upper bound.
4. Pair the limitation that most affects the conclusion with the verification that would resolve it. Re-evaluate both methods on the same new sample. State an adoption decision briefly at the end, only if asked.

**Done when** Readers can recompute the differences from the table and can also see which axes cannot be compared. For short reports, fit the summary, table, limitations, and next verification on roughly one screen.

## Model evaluation and technology selection

Separate the model's output distribution, calibration, and reproducibility, the formulas and thresholds that turn values into verdicts, and the overall system results, and present them in that order. For first-time readers, put the processing diagram and the explanation of symbols first. Also check time, cost, and tokens in the working notes, and distinguish unmeasured from unrecorded. Center the comparison on production-oriented settings, and keep defaults as a reference. When you change a threshold, re-measure through to the final verdict, and note the limits of tuning on the same cases.

For method selection, first show the use cases and selection criteria. For each method, draw in the same layout where the same data passes through, what is stored, and where limits apply. If asked how to choose between them, add a branching example that lets users choose based on their own conditions.
