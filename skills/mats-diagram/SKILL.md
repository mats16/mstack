---
name: mats-diagram
description: "Designs the role of diagrams across the slides and checks how architecture diagrams, branches, screens, and charts read."
---
# Choose the relationship, follow it with the diagram alone

- In the outline, list each slide's visual representation in one line. If the same table keeps repeating, ask whether the reader really looks things up in a matrix. Use a branch when conditions change the destination, steps for staged delegation, and two arrows pointing at the same target for conflicts. When repeating the same diagram for comparison, keep the coordinates and scale and highlight only the differences.
- In architecture diagrams, put people and starting points on the left, processing in the center, and data and external services on the right. For MCP, distinguish the tool being called from the connection target. Enclose ownership boundaries, and label arrows with the action and what is passed. Separate reads from writes, and trace one case with your finger. When redrawing a customer's original diagram, check tiers, containment, and connections against the original.
- Branches from a common origin go left to right. For allocations, check the parent total against the sum of the branches. Put options at the same height, contrasts at the same width, and give series a consistent legend and colors. Align bar baselines and units, and also show values directly.
- For product and customer logos, use available official assets and record the source. Do not give generic substitute symbols a product-specific meaning. Add borders to pale screenshots and zoom in on what to click. Split dense diagrams into an overview and close-ups, and check the smallest text and arrows after rendering.

Distinguish control from execution. For example, when drawing MCP calls through Unity Gateway, place Gateway on the path connecting the agent and the tools. Connect Unity Catalog, which manages permissions, with a dotted line from the lower tier to distinguish permission checks from actual calls. Limit this to architectures confirmed for the project.

## Decide how adjacent slides look

From the verb in each slide's key sentence, choose one relationship for the reader to follow by eye. Use tables for cross-checking items, equal-size boxes for parallel examples, position-aligned comparisons for before and after, containment or tree diagrams for breakdowns, and cycle diagrams with a start point and return point for iteration. Omit labels that explain what position already shows.

View thumbnails side by side for runs of similar slides. For example, if 「変更が衝突する」「依頼条件を照合する」「確認後に差し戻す」 are all tables, try a diagram of two people updating the same target first, then a condition table, and finally a flowchart showing where work is sent back. Compare whether the relationship still reads with the headlines hidden. Keep the template for series compared on the same axis. Do not draw nonexistent order or causation just to add diagram variety.

## An overview diagram explaining the division of work

Across the chapter, check whether the same items are listed again even with other slides between the tables. Include tables under diagrams, rows of equal-width cards, and bullet lists. For tables the reader can only read top to bottom, first go back to one real example. For settings, try a filled-in example with annotations. For a tool list and call order, try a diagram linking one input to its return value. For a failure list, try a branch from an observed response to the next place to check. Do not stack the same mapping table under the diagram.

When roles are scattered across several slides, distinguish individual cases from the overall mechanism. In the overview diagram, fit the roles on one slide and show the handoffs from starting point to deliverable, verification, and completion. Write what is passed on the arrows and emphasize who can change what. Do not confuse the number of people in a role with the number of role types. Use permission tables and individual process diagrams for checking details.

Using the diagram alone, trace one case through who assigns the work, who makes changes, and who checks the results. Do not invent roles or routes that are not in the sources. Make anything unspecified recognizable as unspecified.
