# Follow one example to the end

**Goal** Understand the mechanism and reproduce the operation.

1. Choose the operation where readers stumble and the output on success. Fix a single input to use throughout the explanation.
2. Show the input, operation, and result in order on the screen the user sees. Use the same example in a separate diagram of the internal processing path.
3. For engineers, add official feature and resource names, inputs and outputs, call order, failure conditions, and billing units. When comparing approaches, highlight only the paths that differ.
4. Show one failure case, and close with the smallest operation readers can try on their own and its expected result.

**Completion criteria** The figures alone let readers trace how inputs map to outputs, and readers can tell success from failure.

Build each chapter of the main section around the point where the concrete example advances one step. Do not stack a list of questions and a case mapping table at the start. Instead, show the actual input and what readers need to know to answer. Connect settings, processing, and output using the same names and values. Gather only the necessary exhaustive spec lists in the appendix. Close by answering the opening question with the example and showing one step readers can try.

Even with requests like 「詳しく」 or 「枚数は増えてよい」, there is no need to give every available feature its own chapter. The main section takes the shortest path from the question to judging success or failure. Explain terms where they appear, and do not stack previews, chapter dividers, and summaries with the same content. If needed, put environment-specific settings or complete code that readers look up for other purposes in a separate handout they can use at hand, and point to its location from the main section. Test whether the main section alone lets readers judge success and failure. For example, for 「一覧で五つのツールを確認する」, keep the names to cross-check right there. Also keep the execution conditions and the unverified scope.

## Technical explanations

For a product readers have not seen before, show on one slide what it is for, who uses it, and where it fits in existing work. Distinguish research methods, implementation names, and provided features. Reproduce spec limitations by tracing an input example through internal processing, and show at which stage information is lost. For AI-based judgments, separate the model used and its output at each stage from downstream calculations.

## Operation guides

First show what gets installed, which folder it is active in, and what remains and how it is used next. Distinguish environments that are configured automatically from environments where manual configuration was verified to work. Cover the shortest first-time path first, and put variant procedures after it.

Mark the target of each operation on screen. For terminals, use one window per command, make input and responses distinguishable, and keep extra symbols out of copied text. For failures, cross-check the actual response against the success example, the relevant version, and the location of the cause. Mask secret values and make omissions explicit.
