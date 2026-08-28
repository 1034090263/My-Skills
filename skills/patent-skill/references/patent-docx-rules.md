# Patent DOCX Rules

## Fonts

- Chinese body text: Songti, small-four, `12pt`
- English letters and digits: `Times New Roman`, small-four, `12pt`
- Math font: `Cambria Math`
- Page header: Songti, third-size, bold

## Claims

- Prefer `7-10` total claims unless the user requests otherwise.
- For method patents, emphasize method flow and parameters rather than hardware padding.
- Claim 1: each step in its own paragraph.
- Dependent claims: expand key steps with separate substeps like `S1-1`, `S1-2`, `S2-1`.
- Substeps: one per paragraph, first-line indent two Chinese characters.
- Keep claims complete and detailed instead of spreading core content across too many thin claims.
- Target total claims text at about `3000` Chinese characters unless the user requests another range.

## Specification

- Required major headings:
  - `鎶€鏈鍩焋
  - `鑳屾櫙鎶€鏈痐
  - `鍙戞槑鍐呭`
  - `闄勫浘璇存槑`
  - `鍏蜂綋瀹炴柦鏂瑰紡`
- Headings: top-aligned, bold, Songti small-four.
- Headers: single line spacing.
- Specification title: not bold unless explicitly requested.
- Follow the retained template's prose style and pacing.
- Target total specification text at about `5000-10000` Chinese characters unless the user requests another range.

## Formula rules

- Use native Word formulas only.
- Do not use formula screenshots.
- Do not leave formulas as plain text when they should be editable formulas.
- Convert inline variables like `U_i(t)` and `T_{ij}^p` to inline formulas where appropriate.
- Use `Cambria Math` consistently for Word formulas.
- Recheck all superscripts and subscripts after generation.
- Explain each variable near the first formula where it appears.

- Do not place raw LaTeX strings inside a Word math object.
- A formula is considered correct only when Word visually renders superscripts, subscripts, fractions, Greek letters, operators, and large symbols as mathematical notation rather than showing source-like strings.
- For inline formulas, use mixed text-plus-formula paragraphs rather than plain text placeholders.
- For display formulas, use standalone native formula paragraphs.
- Never let unbraced subscripts or superscripts swallow adjacent function arguments. `X_i(k)` must be rendered as `X` with subscript `i` followed by normal `(k)`; `\theta_i(k),v_i(k)` must render as `θ` subscript `i`, normal `(k),`, then `v` subscript `i`, normal `(k)`.
- If writing or patching a custom formula parser, unbraced `_` and `^` arguments may consume only one character or one command. Use braces for multi-character scripts such as `T_{ij}`, `T^{pre,1}_{i,r}`, and `d^{RSU}_{\alpha}`.
- During final QA, inspect OMML subscript/superscript nodes or visually review all formulas where variables are followed by parentheses, such as `X_i(k)`, `T_{ij}(k)`, `\mu_i(n)`, and `\iota_i(\mu_i(m),\mu_i(m+1))`.
- Before delivery, visually verify at least one representative formula each for: subscript, superscript, fraction, Greek symbol, and a multi-term optimization expression.
## Current scripts

- `scripts/rebuild_patent_docs_v7.py`: primary rebuild pipeline for claims, specification, inline formulas, header formatting, and length targets.
- `scripts/refine_patent_package.py`: legacy rewrite pipeline retained for fallback use.
- `scripts/postprocess_patent_docs.py`: secondary cleanup pass for generated outputs.

