# Patent Figure Rules

## Source of truth

- Use the specification and claims as the logic source of truth.
- Match the real step order from the method description before optimizing layout.
- Keep figure module names consistent with the terminology used in the patent text.

## Visual style

- Use black-and-white patent drawing style only.
- White background, black strokes, no gradients, no shadows, no color coding.
- Use native PowerPoint shapes and connectors whenever possible.
- Keep each figure focused on one core technical topic.

## Typography

- Chinese labels: Heiti-style visuals.
- English letters and variable symbols: `Times New Roman`.
- Use larger variable text than default office diagrams.
- Increase subscript and superscript size enough to remain clearly legible.

## Variable handling

- Normalize variables before drawing.
- Prefer forms like `G=(V,E)`, `λ_i(t,ω_s)`, `U_i`, `S_ij`, `R_e`, `α_ij`, `F_ij`, `n_ij`, `L_total`.
- Keep only variables that improve comprehension.
- Remove secondary variables when they crowd the figure without helping the main idea.

## Arrow rules

- For method overview and module workflow figures, prefer horizontal or vertical single-segment arrows.
- Do not use broken polyline arrows unless a clean single-segment alternative is impossible.
- For state-transition figures, diagonal arrows are allowed when they best express state evolution.
- Arrow direction must be checked against the actual method flow before delivery.

## Figure patterns

- Figure 1: overall method flow matching the six main patent steps.
- Figure 2: traffic-graph and edge-attribute construction logic.
- Figure 3: state-transition relationship among idle, occupied, and rebalancing vehicles.
- Figure 4: GNN strategy network pipeline from node input to continuous flow output.
- Figure 5: PINN training and loss structure.
- Figure 6: online execution and integer dispatch correction loop.

## Delivery rules

- Save regenerated figures as native PPT files.
- If an output PPT is open and cannot be overwritten, save a new version with a numeric suffix.
- Keep the generator script reusable and patch the script rather than manually editing dozens of objects by hand.

